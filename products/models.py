from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(unique=True)
    class Meta: db_table = "categories"; verbose_name_plural = "categories"
    def __str__(self): return self.name

class Product(models.Model):
    name        = models.CharField(max_length=200)
    sku         = models.CharField(max_length=50, unique=True)
    category    = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True, related_name="products")
    price       = models.DecimalField(max_digits=10, decimal_places=2)
    cost        = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    stock       = models.IntegerField(default=0)
    description = models.TextField(blank=True)
    is_active   = models.BooleanField(default=True)
    created_at  = models.DateTimeField(auto_now_add=True)
    class Meta: db_table = "products"; ordering = ["name"]
    def __str__(self): return self.name
    @property
    def margin(self):
        if self.price > 0:
            return round(float(self.price - self.cost) / float(self.price) * 100, 1)
        return 0.0