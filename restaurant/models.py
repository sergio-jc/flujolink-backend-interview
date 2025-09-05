from django.db import models
from decimal import Decimal

# Create your models here.
class MenuItem(models.Model):
    name = models.CharField(max_length=200)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    # description = models.TextField(blank=True)
    # available = models.BooleanField(default=True)
    # stock = models.IntegerField(default=0)

    def __str__(self):
        return f"MenuItem {self.name}"

class Table(models.Model):
    name = models.CharField(max_length=20, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)

    # capacity = models.PositiveIntegerField(default=4)
    # class Status(models.TextChoices):
    #     AVAILABLE = "AVAILABLE", "Available"
    #     OCCUPIED = "OCCUPIED", "Occupied"
    # status = models.CharField(max_length=20, choices=Status.choices, default=Status.AVAILABLE)

    def __str__(self):
        return f"Table {self.name}"


class Order(models.Model):
    class Status(models.TextChoices):
        PENDING = "PENDING", "Pending"
        IN_PREPARATION = "IN_PREPARATION", "In preparation"
        READY = "READY", "Ready"
        SERVED = "SERVED", "Served"
        CANCELLED = "CANCELLED", "Cancelled"

    table = models.ForeignKey(Table, related_name='orders', on_delete=models.SET_NULL, null=True)
    waiter = models.ForeignKey('user.User', related_name='orders', on_delete=models.SET_NULL, null=True)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PENDING)
    total = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal('0.00'), blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    # note = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"Order {self.id}"


class OrderItem(models.Model):
    order = models.ForeignKey(Order, related_name='items', on_delete=models.SET_NULL, null=True)
    menu_item = models.ForeignKey(MenuItem, related_name="order_items", on_delete=models.SET_NULL, null=True)
    quantity = models.PositiveIntegerField(default=1)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    # note = models.TextField(blank=True, null=True)
    
    def __str__(self):
        return f"OrderItem {self.id} - {self.menu_item.name if self.menu_item else 'Unknown'} x{self.quantity}"
