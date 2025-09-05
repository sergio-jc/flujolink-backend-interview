from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import MenuItem, Table, Order, OrderItem
from .serializers import (
    MenuItemSerializer,
    TableSerializer,
    OrderSerializer,
    OrderItemSerializer,
)
from .permissions import IsAdminOrReadOnly


class MenuItemViewSet(viewsets.ModelViewSet):
    """
    MenuItem CRUD
    """
    queryset = MenuItem.objects.all()
    serializer_class = MenuItemSerializer
    permission_classes = [IsAdminOrReadOnly]


class TableViewSet(viewsets.ModelViewSet):
    """
    Table CRUD
    """
    queryset = Table.objects.all()
    serializer_class = TableSerializer
    permission_classes = [IsAdminOrReadOnly]


class OrderViewSet(viewsets.ModelViewSet):
    """
    Order CRUD
    """
    queryset = Order.objects.all()
    serializer_class = OrderSerializer

    @action(detail=True, methods=["post"])
    def mark_ready(self, request, pk=None):
        """
        Mark order as READY
        """
        order = self.get_object()
        order.status = Order.Status.READY
        order.save()
        return Response({"status": "Order marked as READY"})


class OrderItemViewSet(viewsets.ModelViewSet):
    """
    OrderItem CRUD
    """
    queryset = OrderItem.objects.all()
    serializer_class = OrderItemSerializer
