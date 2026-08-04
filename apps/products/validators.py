from rest_framework import serializers
from apps.products.models import Product


def validate_name(value):
    value = value.strip()

    if not value:
        raise serializers.ValidationError("Product name is required.")

    if len(value) < 2:
        raise serializers.ValidationError(
            "Product name must be at least 2 characters long."
        )

    return value


def validate_length(value):
    if value <= 0:
        raise serializers.ValidationError("Length must be greater than 0.")

    return value


def validate_width(value):
    if value <= 0:
        raise serializers.ValidationError("Width must be greater than 0.")

    return value


def validate_height(value):
    if value <= 0:
        raise serializers.ValidationError("Height must be greater than 0.")

    return value


def validate_weight(value):
    if value <= 0:
        raise serializers.ValidationError("Weight must be greater than 0.")

    return value


def validate_price(value):
    if value < 0:
        raise serializers.ValidationError("Price must be a positive value.")

    return value
