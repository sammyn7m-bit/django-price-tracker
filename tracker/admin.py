from django.contrib import admin
from .models import PriceRecord, Product


# register product
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "current_price", "last_updated")
    search_fields = ("title", "category")


# register pricerecord
@admin.register(PriceRecord)
class PriceRecordAdmin(admin.ModelAdmin):
    list_display = ("product", "price", "recorded_at")
    list_filter = ("recorded_at",)

