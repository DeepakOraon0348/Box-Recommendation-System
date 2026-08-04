from django.shortcuts import get_object_or_404
from .models import Box


class BoxService:
    @staticmethod
    def create_box(validated_data):
        box = Box.objects.create(**validated_data)
        return box

    @staticmethod
    def get_all_boxes():
        return Box.objects.all()

    @staticmethod
    def get_box_by_id(box_id):
        return get_object_or_404(Box, id=box_id)
