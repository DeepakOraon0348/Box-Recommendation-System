from django.shortcuts import get_object_or_404
from .models import Product


class ProductService:
    @staticmethod
    def create_product(validated_data):
        product = Product.objects.create(**validated_data)
        return product

    @staticmethod
    def get_all_products():
        return Product.objects.all()

    @staticmethod
    def get_product_by_id(product_id):
        return get_object_or_404(Product, id=product_id)
