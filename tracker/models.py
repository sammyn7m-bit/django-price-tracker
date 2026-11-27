from django.db import models


# product model
class Product(models.Model):
    title = models.CharField(max_length = 200)
    url = models.URLField(unique = True)
    category = models.CharField(max_length = 100, default = "General")
    image_url = models.ImageField(null = True, blank = True)
    current_price = models.DecimalField(max_digits = 10, decimal_places = 2)
    last_updated = models.DateTimeField(auto_now_add = True)

    def __str__(self):
        return self.title


# price record model
class PriceRecord(models.Model):
    product = models.ForeignKey(
        Product, on_delete = models.CASCADE, related_name="history"
    )  
    price = models.DecimalField(max_digits = 10, decimal_places = 2)   
    recorded_at = models.DateTimeField(auto_now_add=True)


    class Meta:
        ordering = ["-recorded_at"]

    def __str__(self):
        return f"{self.product.title} - {self.price}"
