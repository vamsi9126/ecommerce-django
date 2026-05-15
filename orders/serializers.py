from rest_framework import serializers
from .models import Customer, Order, OrderItem
from products.models import Product

class CustomerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Customer
        fields = ["id","name","email","phone","city","region","country","created_at"]
        read_only_fields = ["id","created_at"]

class OrderItemSerializer(serializers.ModelSerializer):
    subtotal     = serializers.ReadOnlyField()
    product_name = serializers.SerializerMethodField()
    product_sku  = serializers.SerializerMethodField()
    class Meta:
        model = OrderItem
        fields = ["id","product","product_name","product_sku","quantity","unit_price","subtotal"]
    def get_product_name(self, obj): return obj.product.name if obj.product else ""
    def get_product_sku(self,  obj): return obj.product.sku  if obj.product else ""

class OrderItemCreateSerializer(serializers.Serializer):
    product_id = serializers.PrimaryKeyRelatedField(queryset=Product.objects.filter(is_active=True))
    quantity   = serializers.IntegerField(min_value=1)
    unit_price = serializers.DecimalField(max_digits=10, decimal_places=2)

class OrderSerializer(serializers.ModelSerializer):
    customer = CustomerSerializer(read_only=True)
    items    = OrderItemSerializer(many=True, read_only=True)
    class Meta:
        model = Order
        fields = ["id","order_ref","customer","status","total","notes","ordered_at","updated_at","items"]
        read_only_fields = ["id","order_ref","total","ordered_at","updated_at"]

class OrderCreateSerializer(serializers.Serializer):
    customer_id = serializers.PrimaryKeyRelatedField(queryset=Customer.objects.all())
    items       = OrderItemCreateSerializer(many=True)
    notes       = serializers.CharField(required=False, default="")

    def create(self, validated_data):
        customer = validated_data["customer_id"]
        items    = validated_data["items"]
        notes    = validated_data.get("notes","")
        total    = sum(i["quantity"] * float(i["unit_price"]) for i in items)
        order    = Order.objects.create(customer=customer, total=round(total,2), notes=notes)
        for i in items:
            OrderItem.objects.create(
                order=order, product=i["product_id"],
                quantity=i["quantity"], unit_price=i["unit_price"]
            )
        return order