from django.conf import settings
from django.db import models


class Product(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=8, decimal_places=2)  # price per unit
    unit = models.CharField(
        max_length=20,
        default="unit",
        help_text="e.g. piece, litre, kg, chicken",
    )
    allow_fractional_quantity = models.BooleanField(
        default=False,
        help_text="Allow decimal quantity (e.g. 0.5 kg or 0.5 litre).",
    )
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name


class Order(models.Model):
    PAYMENT_METHOD_CHOICES = [
        ("COD", "Cash On Delivery (COD)"),
        ("UPI", "UPI / Google Pay / PhonePe"),
    ]

    PAYMENT_STATUS_CHOICES = [
        ("pending", "Pending (manual confirmation)"),
        ("paid", "Paid"),
    ]

    customer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="orders",
    )
    full_name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    address = models.TextField()
    city = models.CharField(max_length=100)
    pincode = models.CharField(max_length=10)

    payment_method = models.CharField(
        max_length=10, choices=PAYMENT_METHOD_CHOICES
    )
    payment_status = models.CharField(
        max_length=20,
        choices=PAYMENT_STATUS_CHOICES,
        default="pending",
    )

    upi_reference = models.CharField(
        max_length=100,
        blank=True,
        help_text="Optional UPI transaction reference (for manual confirmation).",
    )

    total_amount = models.DecimalField(max_digits=10, decimal_places=2)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"Order #{self.id} - {self.full_name}"


class OrderItem(models.Model):
    order = models.ForeignKey(
        Order, on_delete=models.CASCADE, related_name="items"
    )
    product = models.ForeignKey(Product, on_delete=models.PROTECT)
    # allow decimal quantity (e.g. 0.5 kg)
    quantity = models.DecimalField(max_digits=6, decimal_places=2)
    price = models.DecimalField(max_digits=8, decimal_places=2)  # price per unit

    def __str__(self):
        return f"{self.product.name} x {self.quantity} {self.product.unit}"

    @property
    def subtotal(self):
        return self.price * self.quantity
