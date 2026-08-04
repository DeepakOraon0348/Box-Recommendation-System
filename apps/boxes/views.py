from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .serializers import *
from .services import *


class AddBoxAPI(APIView):
    def post(self, request):
        serializer = BoxSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        box = BoxService.create_box(serializer.validated_data)

        return Response(
            {
                "message": "Box added successfully.",
                "box": BoxSerializer(box).data,
            },
            status=status.HTTP_201_CREATED,
        )


class GetAllBoxesAPI(APIView):
    def get(self, request):
        boxes = BoxService.get_all_boxes()
        serializer = BoxSerializer(boxes, many=True)
        return Response(
            {
                "message": "All boxes retrieved successfully.",
                "data": serializer.data,
            },
            status=status.HTTP_200_OK,
        )


class GetBoxAPI(APIView):
    def get(self, request):
        box_id = request.query_params.get("box_id")
        if not box_id:
            return Response(
                {"message": "Box ID is required."},
                status=status.HTTP_400_BAD_REQUEST,
            )
        box = BoxService.get_box_by_id(box_id=box_id)
        serializer = BoxSerializer(box)
        return Response(
            {
                "message": "Box retrieved successfully.",
                "data": serializer.data,
            },
            status=status.HTTP_200_OK,
        )
