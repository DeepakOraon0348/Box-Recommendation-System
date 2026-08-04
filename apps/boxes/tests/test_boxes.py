from django.test import TestCase
from apps.boxes.models import Box


class BoxModelTest(TestCase):

    def test_create_box(self):
        box = Box.objects.create(
            name="Medium Box",
            internal_length=40,
            internal_width=30,
            internal_height=20,
            max_weight=5,
            cost=70,
        )

        self.assertEqual(box.name, "Medium Box")
        self.assertEqual(box.cost, 70)
