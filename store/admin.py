from django.contrib import admin
from .models import Product, Order, OrderItem


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("name", "price", "unit", "allow_fractional_quantity", "is_active")
    list_filter = ("is_active", "unit", "allow_fractional_quantity")
    search_fields = ("name", "slug")
    prepopulated_fields = {"slug": ("name",)}


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = ("product", "quantity", "price", "subtotal")

    def subtotal(self, obj):
        return obj.subtotal


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "full_name",
        "phone",
        "payment_method",
        "payment_status",
        "total_amount",
        "created_at",
    )
    list_filter = ("payment_method", "payment_status", "created_at")
    search_fields = ("full_name", "phone", "id")
    inlines = [OrderItemInline]
    readonly_fields = ("created_at", "total_amount")
