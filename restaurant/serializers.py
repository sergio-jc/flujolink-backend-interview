from rest_framework import serializers
from .models import MenuItem, Table, Order, OrderItem


class MenuItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = MenuItem
        fields = ["id", "name", "price", "created_at", "updated_at"]
        read_only_fields = ["id", "created_at", "updated_at"]


class TableSerializer(serializers.ModelSerializer):
    class Meta:
        model = Table
        fields = ["id", "name", "created_at"]
        read_only_fields = ["id", "created_at"]


class OrderItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = OrderItem
        fields = ["id", "order", "menu_item", "quantity", "price"]
        read_only_fields = ["id"]


class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True, read_only=True)

    class Meta:
        model = Order
        fields = [
            "id",
            "table",
            "waiter",
            "status",
            "total",
            "created_at",
            "updated_at",
            "items",
        ]
        read_only_fields = ["id", "total", "created_at", "updated_at"]
