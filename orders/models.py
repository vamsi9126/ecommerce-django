import random, string
from django.db import models
from products.models import Product

class Customer(models.Model):
    name       = models.CharField(max_length=100)
    email      = models.EmailField(unique=True)
    phone      = models.CharField(max_length=20, blank=True)
    city       = models.CharField(max_length=100, blank=True)
    region     = models.CharField(max_length=100, blank=True)
    country    = models.CharField(max_length=100, default="United Kingdom")
    created_at = models.DateTimeField(auto_now_add=True)
    class Meta: db_table = "customers"; ordering = ["name"]
    def __str__(self): return self.name

class Order(models.Model):
    STATUS_CHOICES = [
        ("pending","Pending"), ("processing","Processing"), ("shipped","Shipped"),
        ("delivered","Delivered"), ("cancelled","Cancelled"), ("refunded","Refunded"),
    ]
    order_ref  = models.CharField(max_length=20, unique=True, blank=True)
    customer   = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name="orders")
    status     = models.CharField(max_length=20, choices=STATUS_CHOICES, default="pending")
    total      = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    notes      = models.TextField(blank=True)
    ordered_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    class Meta: db_table = "orders"; ordering = ["-ordered_at"]
    def __str__(self): return self.order_ref
    def save(self, *args, **kwargs):
        if not self.order_ref:
            self.order_ref = "ORD-" + "".join(random.choices(string.ascii_uppercase + string.digits, k=8))
        super().save(*args, **kwargs)

class OrderItem(models.Model):
    order      = models.ForeignKey(Order, on_delete=models.CASCADE, related_name="items")
    product    = models.ForeignKey(Product, on_delete=models.SET_NULL, null=True, related_name="order_items")
    quantity   = models.IntegerField()
    unit_price = models.DecimalField(max_digits=10, decimal_places=2)
    class Meta: db_table = "order_items"
    @property
    def subtotal(self): return round(self.quantity * float(self.unit_price), 2)