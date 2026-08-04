from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .serializers import *
from .services import *


class AddProductAPI(APIView):
    def post(self, request):
        serializer = ProductSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        products = ProductService.create_product(serializer.validated_data)

        return Response(
            {
                "message": "Product added successfully.",
                "product": ProductSerializer(products).data,
            },
            status=status.HTTP_201_CREATED,
        )


class GetAllProductsAPI(APIView):
    def get(self, request):
        get_all_products = ProductService.get_all_products()
        serializer = ProductSerializer(get_all_products, many=True)
        return Response(
            {
                "message": "All products retrieved successfully.",
                "data": serializer.data,
            },
            status=status.HTTP_200_OK,
        )


class GetProductAPI(APIView):
    def get(self, request):
        product_id = request.query_params.get("product_id")
        if not product_id:
            return Response(
                {"message": "Product ID is required."},
                status=status.HTTP_400_BAD_REQUEST,
            )
        product = ProductService.get_product_by_id(product_id=product_id)
        serializer = ProductSerializer(product)
        return Response(
            {
                "message": "Product retrieved successfully.",
                "data": serializer.data,
            },
            status=status.HTTP_200_OK,
        )
