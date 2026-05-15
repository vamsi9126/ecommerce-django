from django.contrib import admin
from .models import Customer, Order, OrderItem

@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display  = ["name","email","city","region","created_at"]
    search_fields = ["name","email"]

class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display  = ["order_ref","customer","status","total","ordered_at"]
    list_filter   = ["status"]
    search_fields = ["order_ref","customer__name"]
    inlines       = [OrderItemInline]