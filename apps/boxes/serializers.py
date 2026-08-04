from rest_framework import serializers

from .models import Box
from .validators import *


class BoxSerializer(serializers.ModelSerializer):

    name = serializers.CharField(validators=[validate_name])

    internal_length = serializers.DecimalField(
        max_digits=8,
        decimal_places=2,
        validators=[validate_inner_length],
    )

    internal_width = serializers.DecimalField(
        max_digits=8,
        decimal_places=2,
        validators=[validate_inner_width],
    )

    internal_height = serializers.DecimalField(
        max_digits=8,
        decimal_places=2,
        validators=[validate_inner_height],
    )

    max_weight = serializers.DecimalField(
        max_digits=8,
        decimal_places=2,
        validators=[validate_max_weight],
    )

    cost = serializers.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[validate_cost],
    )

    class Meta:
        model = Box
        fields = "__all__"
