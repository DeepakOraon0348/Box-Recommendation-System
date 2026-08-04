from django.test import TestCase

from apps.products.models import Product
from apps.orders.models import Order, OrderItem


class OrderTest(TestCase):

    def test_create_order_item(self):

        product = Product.objects.create(
            name="Laptop", length=35, width=25, height=5, weight=2, price=55000
        )

        order = Order.objects.create()

        item = OrderItem.objects.create(
            order=order, product=product, quantity=2, unit_price=55000
        )

        self.assertEqual(item.quantity, 2)
        self.assertEqual(item.product.name, "Laptop")
