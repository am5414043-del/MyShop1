from django.db import models

# Contact Table
class Contact(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=150, blank=True)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


# Farmer Table
class Farmer(models.Model):
    full_name = models.CharField(max_length=255, null=True, blank=True)
    username = models.CharField(max_length=100, unique=True)
    mobile = models.CharField(max_length=15)
    email = models.EmailField(blank=True, null=True)
    password = models.CharField(max_length=255)  # store hashed password
    address = models.TextField()
    city = models.CharField(max_length=20)
    pincode = models.CharField(max_length=6)
    state = models.CharField(max_length=20)

    def __str__(self):
        return self.username


# Fertilizers Table
# myshop/models.py
from django.db import models

class Fertilizer(models.Model):
    name = models.CharField(max_length=100)
    original_price = models.DecimalField(max_digits=10, decimal_places=2)
    discounted_price = models.DecimalField(max_digits=10, decimal_places=2)
    discount = models.IntegerField()
    image = models.ImageField(upload_to='fertilizers/')
    category = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return f"{self.id} - {self.name}"

class Pesticide(models.Model):
    name = models.CharField(max_length=100)
    original_price = models.DecimalField(max_digits=10, decimal_places=2)
    discounted_price = models.DecimalField(max_digits=10, decimal_places=2)
    discount = models.IntegerField()
    image = models.ImageField(upload_to='pesticides/')
    category = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return f"{self.id} - {self.name}"

class Herbicides(models.Model):
    name = models.CharField(max_length=100)
    original_price = models.DecimalField(max_digits=10, decimal_places=2)
    discounted_price = models.DecimalField(max_digits=10, decimal_places=2)
    discount = models.IntegerField()
    image = models.ImageField(upload_to='herbicides/')
    category = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return f"{self.id} - {self.name}"

class Seeds(models.Model):
    name = models.CharField(max_length=100)
    original_price = models.DecimalField(max_digits=10, decimal_places=2)
    discounted_price = models.DecimalField(max_digits=10, decimal_places=2)
    discount = models.IntegerField()
    image = models.ImageField(upload_to='seeds/')
    category = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return f"{self.id} - {self.name}"
    
class Water_Soluable(models.Model):
    name = models.CharField(max_length=100)
    original_price = models.DecimalField(max_digits=10, decimal_places=2)
    discounted_price = models.DecimalField(max_digits=10, decimal_places=2)
    discount = models.IntegerField()
    image = models.ImageField(upload_to='watersolable/')
    category = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return f"{self.id} - {self.name}"

class SuperSaver(models.Model):
    name = models.CharField(max_length=100)
    original_price = models.DecimalField(max_digits=10, decimal_places=2)
    discounted_price = models.DecimalField(max_digits=10, decimal_places=2)
    discount = models.IntegerField()
    image = models.ImageField(upload_to='supersaver/')
    category = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return f"{self.id} - {self.name}"

class Premium_View(models.Model):
    name = models.CharField(max_length=100)
    original_price = models.DecimalField(max_digits=10, decimal_places=2)
    discounted_price = models.DecimalField(max_digits=10, decimal_places=2)
    discount = models.IntegerField()
    image = models.ImageField(upload_to='premiumview/')
    category = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return f"{self.id} - {self.name}"
    
from django.db import models

class InvoiceCounter(models.Model):
    latest_invoice_number = models.PositiveIntegerField(default=0)

    @classmethod
    def get_next_invoice_number(cls):
        # Get or create the counter instance
        counter, created = cls.objects.get_or_create(pk=1)
        # Increment the invoice number
        counter.latest_invoice_number += 1
        counter.save()
        return counter.latest_invoice_number
    
class Cart(models.Model):
    farmer = models.ForeignKey(Farmer, on_delete=models.CASCADE, related_name='cart')
    product_type = models.CharField(max_length=50)  # e.g., 'Fertilizer', 'Pesticide'
    product_id = models.PositiveIntegerField()  # ID of the product
    quantity = models.PositiveIntegerField(default=1)
    added_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.farmer.username}'s cart: {self.product_type} ({self.product_id}) x {self.quantity}"

# Wishlist Item Model
class Wishlist(models.Model):
    farmer = models.ForeignKey(Farmer, on_delete=models.CASCADE, related_name='wishlist')
    product_type = models.CharField(max_length=50)  # e.g., 'Fertilizer', 'Pesticide'
    product_id = models.PositiveIntegerField()  # ID of the product
    added_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.farmer.username}'s wishlist: {self.product_type} ({self.product_id})"

# Order History Model
class OrderHistory(models.Model):
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Shipped', 'Shipped'),
        ('Delivered', 'Delivered'),
        ('Cancelled', 'Cancelled'),
    ]
    farmer = models.ForeignKey(Farmer, on_delete=models.CASCADE, related_name='orders')
    product_type = models.CharField(max_length=50)  # e.g., 'fertilizer', 'pesticide'
    product_id = models.PositiveIntegerField()     # ID of the product
    product_name = models.CharField(max_length=255, null=True, blank=True)
    quantity = models.PositiveIntegerField()
    total_amount = models.DecimalField(max_digits=10, decimal_places=2)
    invoice_number = models.CharField(max_length=20)
    order_date = models.DateTimeField(auto_now_add=True)
    payment_method = models.CharField(max_length=50, default='Cash on Delivery')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')

    def __str__(self):
        return f"Order {self.invoice_number} by {self.farmer.username}"