#### PriceWatch — Automated Web Scraping & Price Tracker

**PriceWatch** is a full-stack web scraping and price-monitoring Progressive Web App (PWA) built with **Django**, **BeautifulSoup4**, and **HTMX**. It scrapes product listings across paginated pages, logs historical price changes in a relational database, and provides instant live search and sorting on a mobile-first interface. 

#### Features

* **Automated CLI Scraper:** Custom Django management command (python manage.py scrape_books --pages N) built with requests and BeautifulSoup4 to extract titles, prices, product URLs, and cover images.
* **Historical Price Tracking:** Separates Product records from PriceRecord snapshots, appending a new timestamped entry whenever a product is first discovered or its price changes.
* **Class-Based Views & HTMX Live Search:** Uses Django ListView and DetailView with HTMX partial rendering (HX-Request) for instant search filtering and price sorting without full-page reloads.
* **Progressive Web App (PWA):** Includes a web app manifest, PNG icons, and an offline-first Service Worker (/sw.js) so users can install the app on mobile devices.
* **Environment-Based Configuration:** Uses python-dotenv and .env to keep secret keys and deployment settings out of version control.

#### Tech Stack

* **Backend:** Python 3, Django
* **Web Scraping:** requests, beautifulsoup4
* **Frontend:** Django Templates, HTMX, Custom Responsive CSS
* **Database:** SQLite (development), PostgreSQL-ready
* **PWA:** Web App Manifest (manifest.json), Service Worker (sw.js)

#### Project Structure

ASCII diagram

Download

Show Code

Hide Code

Download diagram SVG

ASCII

django-price-tracker/
├── config/                     # Django project settings & root URLs
├── tracker/
│   ├── management/
│   │   └── commands/
│   │       └── scrape_books.py # Custom scraper management command
│   ├── static/tracker/
│   │   ├── css/style.css       # Mobile-first external stylesheet
│   │   ├── icons/              # PWA app icons (192x192, 512x512)
│   │   └── manifest.json       # PWA manifest
│   ├── templates/tracker/
│   │   ├── partials/
│   │   │   └── product_grid.html
│   │   ├── base.html
│   │   ├── product_detail.html
│   │   ├── product_list.html
│   │   └── sw.js               # Service worker template
│   ├── admin.py
│   ├── models.py               # Product & PriceRecord models
│   ├── urls.py
│   └── views.py                # Class-based views (ListView, DetailView)
├── .env.example
├── .gitignore
├── manage.py
└── requirements.txt

Use code with caution.

Copy code text to clipboard.

#### Local Setup & Installation

#### 1. Clone the Repository

bash

git clone https://github.com/YOUR_USERNAME/django-price-tracker.git
cd django-price-tracker

Use code with caution.

Copy code text to clipboard.

#### 2. Create and Activate a Virtual Environment

bash

python -m venv venv
source venv/bin/activate

Use code with caution.

Copy code text to clipboard.

#### 3. Install Dependencies

bash

pip install -r requirements.txt

Use code with caution.

Copy code text to clipboard.

#### 4. Configure Environment Variables

Copy .env.example to .env and set your SECRET_KEY: 

bash

cp .env.example .env

Use code with caution.

Copy code text to clipboard.

#### 5. Run Database Migrations

bash

python manage.py migrate

Use code with caution.

Copy code text to clipboard.

#### 6. Scrape Initial Product Data

Run the custom management command to populate the database (defaults to 2 pages / 40 items): 

bash

python manage.py scrape_books --pages 2

Use code with caution.

Copy code text to clipboard.

#### 7. Start the Development Server

bash

python manage.py runserver

Use code with caution.

Copy code text to clipboard.

Open **http://localhost:8000/** in your browser. 

#### Roadmap (Planned Upgrades)

* [ ] **Multi-Store Scrapers:** Add modular scrapers for regional e-commerce platforms (e.g., Jumia, Kilimall) feeding into the shared Product schema.
* [ ] **Price Analytics (pandas):** Compute 30-day rolling averages, all-time lows, and discount percentage badges from PriceRecord history.
* [ ] **Price Drop Predictions & Anomaly Detection (scikit-learn):** Flag artificial pre-sale price spikes and forecast likely price drops.
* [ ] **REST API (djangorestframework):** Expose read-only JSON endpoints (/api/products/) alongside the PWA frontend.
* [ ] **Automated Scheduling:** Schedule periodic scraping via cron or Celery with email/push alerts on target price drops.

#### Disclaimer

This project currently uses [Books to Scrape](https://books.toscrape.com/), a public sandbox built specifically for testing web scrapers. When extending to live commercial websites, always review robots.txt, respect rate limits, and comply with site terms of service.

