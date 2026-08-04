from rest_framework import serializers
from apps.boxes.models import Box


def validate_name(value):
    value = value.strip()

    if not value:
        raise serializers.ValidationError("Box name is required.")

    if Box.objects.filter(name__iexact=value).exists():
        raise serializers.ValidationError("Box with this name already exists.")

    return value


def validate_inner_length(value):
    if value <= 0:
        raise serializers.ValidationError("Length must be greater than 0.")

    return value


def validate_inner_width(value):
    if value <= 0:
        raise serializers.ValidationError("Width must be greater than 0.")

    return value


def validate_inner_height(value):
    if value <= 0:
        raise serializers.ValidationError("Height must be greater than 0.")

    return value


def validate_max_weight(value):
    if value <= 0:
        raise serializers.ValidationError("Maximum weight must be greater than 0.")
    return value


def validate_cost(value):
    if value < 0:
        raise serializers.ValidationError("Cost cannot be negative.")
    return value
