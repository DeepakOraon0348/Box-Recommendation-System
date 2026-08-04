from decimal import Decimal

from django.shortcuts import get_object_or_404

from apps.orders.models import Order
from apps.boxes.models import Box


class RecommendationService:

    @staticmethod
    def recommend_box(order_id):

        order = get_object_or_404(Order, id=order_id)

        items = order.items.select_related("product")

        total_weight = Decimal("0.00")
        required_length = Decimal("0.00")
        required_width = Decimal("0.00")
        required_height = Decimal("0.00")

        for item in items:

            product = item.product

            total_weight += product.weight * item.quantity

            required_length = max(required_length, product.length)

            required_width = max(required_width, product.width)

            required_height += product.height * item.quantity

        suitable_boxes = Box.objects.filter(
            internal_length__gte=required_length,
            internal_width__gte=required_width,
            internal_height__gte=required_height,
            max_weight__gte=total_weight,
        ).order_by("cost")

        if not suitable_boxes.exists():
            return None

        return suitable_boxes.first()
