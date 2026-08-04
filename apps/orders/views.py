from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .serializers import *
from .services import *


# Create your views here.
class CreateOrderAPI(APIView):
    def post(self, request):
        serializer = OrderSerializer(data=request.data)
        if serializer.is_valid():
            order = OrderService.create_order(serializer.validated_data)
            return Response(
                {"message": "Order created successfully", "order_id": order.id},
                status=status.HTTP_201_CREATED,
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class GetAllOrderAPI(APIView):
    def get(self, request):
        orders = OrderService.get_all_orders()
        serializers = OrderSerializer(orders, many=True)
        return Response(
            {
                "message": "All orders",
                "data": serializers.data,
            },
            status=status.HTTP_200_OK,
        )


class CreateOrderItemsAPI(APIView):
    def post(self, request):
        serializer = OrderItemSerializer(data=request.data)

        if serializer.is_valid():
            order_item = OrderItemService.create_order_item(serializer.validated_data)

            return Response(
                {
                    "message": "Order item created successfully",
                    "order_item": OrderItemSerializer(order_item).data,
                },
                status=status.HTTP_201_CREATED,
            )

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class GetAllOrderItemsAPI(APIView):
    def get(self, request):
        ordersitems = OrderItemService.get_all_order_items()

        serializers = OrderItemSerializer(ordersitems, many=True)

        return Response(
            {"message": "all orders items", "data": serializers.data},
            status=status.HTTP_200_OK,
        )
