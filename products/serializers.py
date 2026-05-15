from rest_framework import serializers
from .models import Category, Product

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ["id", "name", "slug"]

class ProductSerializer(serializers.ModelSerializer):
    category = CategorySerializer(read_only=True)
    category_id = serializers.PrimaryKeyRelatedField(
        queryset=Category.objects.all(), source="category", write_only=True, required=False
    )
    margin = serializers.ReadOnlyField()
    class Meta:
        model = Product
        fields = ["id","name","sku","category","category_id","price","cost","stock",
                  "description","is_active","margin","created_at"]
        read_only_fields = ["id","created_at","margin"]