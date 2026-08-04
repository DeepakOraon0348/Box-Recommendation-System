from rest_framework import serializers

from .models import Product
from .validators import *


class ProductSerializer(serializers.ModelSerializer):

    name = serializers.CharField(validators=[validate_name])

    length = serializers.DecimalField(
        max_digits=8, decimal_places=2, validators=[validate_length]
    )

    width = serializers.DecimalField(
        max_digits=8, decimal_places=2, validators=[validate_width]
    )

    height = serializers.DecimalField(
        max_digits=8, decimal_places=2, validators=[validate_height]
    )

    weight = serializers.DecimalField(
        max_digits=8, decimal_places=2, validators=[validate_weight]
    )

    price = serializers.DecimalField(
        max_digits=10, decimal_places=2, validators=[validate_price]
    )

    class Meta:
        model = Product
        fields = "__all__"
