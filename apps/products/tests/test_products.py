from django.test import TestCase
from apps.products.models import Product


class ProductModelTest(TestCase):

    def test_create_product(self):
        product = Product.objects.create(
            name="Laptop",
            length=35.50,
            width=25.00,
            height=4.50,
            weight=2.20,
            price=55000,
        )

        self.assertEqual(product.name, "Laptop")
        self.assertEqual(product.price, 55000)
