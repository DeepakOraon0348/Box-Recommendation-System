from django.test import TestCase

from apps.products.models import Product
from apps.boxes.models import Box
from apps.orders.models import Order, OrderItem
from apps.recommendation.services import RecommendationService


class RecommendationTest(TestCase):

    def setUp(self):

        self.product = Product.objects.create(
            name="Laptop", length=35, width=25, height=5, weight=2, price=55000
        )

        Box.objects.create(
            name="Small",
            internal_length=20,
            internal_width=20,
            internal_height=10,
            max_weight=2,
            cost=40,
        )

        Box.objects.create(
            name="Medium",
            internal_length=40,
            internal_width=30,
            internal_height=20,
            max_weight=5,
            cost=70,
        )

        self.order = Order.objects.create()

        OrderItem.objects.create(
            order=self.order, product=self.product, quantity=1, unit_price=55000
        )

    def test_recommend_box(self):

        box = RecommendationService.recommend_box(self.order.id)

        self.assertEqual(box.name, "Medium")
