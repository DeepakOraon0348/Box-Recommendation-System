from django.shortcuts import get_object_or_404
from .models import *


class OrderService:
    @staticmethod
    def create_order(validated_data):
        order = Order.objects.create(**validated_data)
        return order

    @staticmethod
    def get_all_orders():
        return Order.objects.all()

    @staticmethod
    def get_order_by_id(order_id):
        return get_object_or_404(Order, id=order_id)


class OrderItemService:
    @staticmethod
    def create_order_item(validated_data):
        return OrderItem.objects.create(**validated_data)

    @staticmethod
    def get_all_order_items():
        return OrderItem.objects.all()

    @staticmethod
    def get_order_item_by_id(order_item_id):
        return get_object_or_404(OrderItem, id=order_item_id)
