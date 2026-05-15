"""
seed.py - Populate database with 12 months of realistic sample data.
Run: python manage.py shell < seed.py   OR   python seed.py
"""
import os, sys, django, random, string
from datetime import timedelta
os.environ.setdefault("DJANGO_SETTINGS_MODULE","ecommerce_project.settings")
sys.path.insert(0, os.path.dirname(__file__))
django.setup()

from django.utils import timezone
from accounts.models import User
from products.models import Category, Product
from orders.models import Customer, Order, OrderItem

print("Seeding database...")

# Users
for uname,email,fn,pw,role in [
    ("admin",  "admin@shop.com",  "Admin User",  "admin123",  "admin"),
    ("analyst","analyst@shop.com","Jane Analyst","analyst123","analyst"),
    ("viewer", "viewer@shop.com", "Bob Viewer",  "viewer123", "viewer"),
]:
    if not User.objects.filter(username=uname).exists():
        User.objects.create_user(username=uname,email=email,first_name=fn.split()[0],
                                 last_name=fn.split()[-1],password=pw,role=role)
print("  ✓ Users")

# Categories
cats = {}
for name,slug in [("Electronics","electronics"),("Clothing","clothing"),
                   ("Home & Garden","home-garden"),("Sports","sports"),
                   ("Books","books"),("Beauty","beauty")]:
    c,_ = Category.objects.get_or_create(slug=slug,defaults={"name":name})
    cats[slug] = c
print("  ✓ Categories")

# Products
prods = []
for name,sku,cat,price,cost,stock in [
    ("Wireless Headphones Pro","EL-001","electronics",89.99,38.00,245),
    ("Bluetooth Speaker Mini","EL-002","electronics",49.99,18.00,180),
    ("USB-C Charging Hub","EL-003","electronics",34.99,12.00,320),
    ("Smart Watch Series X","EL-004","electronics",199.99,85.00,95),
    ("Laptop Stand Adjustable","EL-005","electronics",29.99,10.00,410),
    ("Men's Running Jacket","CL-001","clothing",59.99,22.00,130),
    ("Women's Yoga Leggings","CL-002","clothing",39.99,14.00,280),
    ("Classic Cotton T-Shirt","CL-003","clothing",19.99,6.00,600),
    ("Coffee Maker Deluxe","HG-001","home-garden",79.99,32.00,145),
    ("Non-Stick Pan Set","HG-002","home-garden",54.99,20.00,200),
    ("Yoga Mat Premium","SP-001","sports",44.99,15.00,310),
    ("Resistance Band Set","SP-002","sports",24.99,8.00,420),
    ("Python Programming Guide","BK-001","books",29.99,8.00,195),
    ("Vitamin C Serum","BE-001","beauty",24.99,7.00,290),
    ("Moisturising Day Cream","BE-002","beauty",19.99,6.00,350),
]:
    p,_ = Product.objects.get_or_create(sku=sku,defaults={"name":name,"category":cats[cat],
                                                           "price":price,"cost":cost,"stock":stock})
    prods.append(p)
print("  ✓ Products")

# Customers
customers = []
for name,email,phone,city,region in [
    ("Alice Johnson","alice@email.com","07700111001","London","South East"),
    ("Bob Williams","bob@email.com","07700111002","Manchester","North West"),
    ("Carol Smith","carol@email.com","07700111003","Birmingham","West Midlands"),
    ("David Brown","david@email.com","07700111004","Leeds","Yorkshire"),
    ("Emma Davis","emma@email.com","07700111005","Glasgow","Scotland"),
    ("Frank Wilson","frank@email.com","07700111006","Bristol","South West"),
    ("Grace Taylor","grace@email.com","07700111007","Edinburgh","Scotland"),
    ("Henry Moore","henry@email.com","07700111008","Liverpool","North West"),
    ("Isabel Thomas","isabel@email.com","07700111009","Cardiff","Wales"),
    ("Jack Jackson","jack@email.com","07700111010","Sheffield","Yorkshire"),
]:
    c,_ = Customer.objects.get_or_create(email=email,
          defaults={"name":name,"phone":phone,"city":city,"region":region})
    customers.append(c)
print("  ✓ Customers")

# Orders (12 months)
statuses = ["delivered","delivered","delivered","shipped","processing","pending","cancelled"]
count = 0
for days_ago in range(365,0,-1):
    daily = random.choices([0,1,2,3],weights=[25,40,25,10])[0]
    for _ in range(daily):
        customer = random.choice(customers)
        chosen   = random.sample(prods, random.randint(1,3))
        total    = 0.0
        items    = []
        for p in chosen:
            qty = random.randint(1,3)
            total += qty * float(p.price)
            items.append((p,qty,float(p.price)))
        order = Order(customer=customer,status=random.choice(statuses),total=round(total,2))
        order.save()
        # Backdate
        Order.objects.filter(pk=order.pk).update(
            ordered_at=timezone.now()-timedelta(days=days_ago)
        )
        for p,qty,price in items:
            OrderItem.objects.create(order=order,product=p,quantity=qty,unit_price=price)
        count += 1
print(f"  ✓ {count} Orders")
print("\n✅ Seed complete!")
print("  admin / admin123 | analyst / analyst123 | viewer / viewer123")