from rest_framework import serializers

from .models import Product
from apps.boxes.models import Box
from apps.orders.models import *


class RecommendationSerializer(serializers.Serializer):
    product_id = serializers.IntegerField()
    box_id = serializers.IntegerField()
