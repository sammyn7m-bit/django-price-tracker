import time
from decimal import Decimal
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup
from django.core.management.base import BaseCommand

from tracker.models import PriceRecord, Product


class Command(BaseCommand):
    help = "Scrapes book prices from ://toscrape.com and updates price history"

    def add_arguments(self, parser):
        parser.add_argument(
            "--pages",
            type=int,
            default=2,
            help="Number of catalogue pages to scrape (default: 2)",
        )

    def handle(self, *args, **options):
        max_pages = options["pages"]
        base_url = "https://books.toscrape.com/"
        current_url = base_url
        headers = {"User-Agent": "Mozilla/5.0"}

        created_count = 0
        updated_count = 0

        for page_num in range(1, max_pages + 1):
            if not current_url:
                break

            self.stdout.write(f"Scraping page {page_num}: {current_url}")
            response = requests.get(current_url, headers=headers, timeout=15)
            response.encoding = "utf-8"  # Prevents Â£ symbol encoding bugs
            response.raise_for_status()

            soup = BeautifulSoup(response.text, "html.parser")
            books = soup.select("article.product_pod")

            for book in books:
                title_tag = book.select_one("h3 > a")
                price_tag = book.select_one("p.price_color")
                img_tag = book.select_one("div.image_container img")

                if not (title_tag and price_tag):
                    continue

                title = title_tag.get("title", "").strip()
                product_url = urljoin(current_url, title_tag.get("href", ""))
                image_url = (
                    urljoin(current_url, img_tag.get("src", "")) if img_tag else ""
                )

                # Clean "£51.77" -> Decimal("51.77")
                raw_price = price_tag.get_text(strip=True).replace("£", "").strip()
                price = Decimal(raw_price)

                product, created = Product.objects.update_or_create(
                    url=product_url,
                    defaults={
                        "title": title,
                        "category": "Books",
                        "image_url": image_url,
                        "current_price": price,
                    },
                )

                # Log price history only if new or price changed
                last_record = product.history.first()
                if created or not last_record or last_record.price != price:
                    PriceRecord.objects.create(product=product, price=price)

                if created:
                    created_count += 1
                else:
                    updated_count += 1

            # Find next page link
            next_link = soup.select_one("li.next > a")
            current_url = (
                urljoin(current_url, next_link["href"])
                if next_link and next_link.get("href")
                else None
            )
            time.sleep(1)  # Polite pause between requests

        self.stdout.write(
            self.style.SUCCESS(
                f"Done! Created {created_count} products, updated {updated_count}."
            )
        )

