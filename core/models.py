from django.db import models
from django.contrib.auth.models import User


# ================= CHEF =================

class Chef(models.Model):

    name = models.CharField(
        max_length=100
    )

    bio = models.TextField()

    speciality = models.CharField(
        max_length=100
    )

    image = models.ImageField(
        upload_to='chefs/',
        blank=True,
        null=True
    )

    rating = models.DecimalField(
        max_digits=3,
        decimal_places=1,
        default=0
    )

    def __str__(self):
        return self.name


# ================= CATEGORY =================

class Category(models.Model):

    name = models.CharField(
        max_length=100
    )

    def __str__(self):
        return self.name


# ================= DISH =================

class Dish(models.Model):

    name = models.CharField(
        max_length=150
    )

    description = models.TextField()

    price = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    image = models.ImageField(
        upload_to='dishes/',
        blank=True,
        null=True
    )

    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE
    )

    chef = models.ForeignKey(
        Chef,
        on_delete=models.CASCADE
    )

    availability = models.BooleanField(
        default=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.name


# ================= ORDER =================

class Order(models.Model):

    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Confirmed', 'Confirmed'),
        ('Preparing', 'Preparing'),
        ('Delivered', 'Delivered'),
        ('Cancelled', 'Cancelled'),
    ]

    customer = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    total_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    address = models.TextField(
        blank=True
    )

    city = models.CharField(
        max_length=100,
        blank=True
    )

    pincode = models.CharField(
        max_length=10,
        blank=True
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Pending'
    )

    order_date = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"Order #{self.id}"


# ================= ORDER ITEM =================

class OrderItem(models.Model):

    order = models.ForeignKey(
        Order,
        on_delete=models.CASCADE
    )

    dish = models.ForeignKey(
        Dish,
        on_delete=models.CASCADE
    )

    quantity = models.PositiveIntegerField(
        default=1
    )

    price = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    def __str__(self):
        return f"{self.dish.name} - {self.quantity}"


# ================= REVIEW =================

class Review(models.Model):

    customer = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    dish = models.ForeignKey(
        Dish,
        on_delete=models.CASCADE
    )

    rating = models.PositiveIntegerField()

    comment = models.TextField()

    def __str__(self):
        return f"{self.dish.name} - {self.rating}"


# ================= FAVORITE =================

class Favorite(models.Model):

    customer = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    dish = models.ForeignKey(
        Dish,
        on_delete=models.CASCADE
    )

    def __str__(self):
        return f"{self.customer.username} - {self.dish.name}"


# ================= ADDRESS =================

class Address(models.Model):

    customer = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    address = models.TextField()

    city = models.CharField(
        max_length=100
    )

    pincode = models.CharField(
        max_length=10
    )

    def __str__(self):
        return f"{self.customer.username} - {self.city}"


# ================= CART ITEM =================

class CartItem(models.Model):

    customer = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    dish = models.ForeignKey(
        Dish,
        on_delete=models.CASCADE
    )

    quantity = models.PositiveIntegerField(
        default=1
    )

    added_at = models.DateTimeField(
        auto_now_add=True
    )

    def total_price(self):

        return self.dish.price * self.quantity

    def __str__(self):
        return f"{self.customer.username} - {self.dish.name}"