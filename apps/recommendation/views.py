from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from apps.boxes.serializers import BoxSerializer
from .services import RecommendationService


class RecommendBoxAPI(APIView):

    def get(self, request):
        order_id = request.query_params.get("order_id")
        box = RecommendationService.recommend_box(order_id=order_id)

        if box is None:
            return Response(
                {"message": "No suitable box found."},
                status=status.HTTP_404_NOT_FOUND,
            )

        return Response(
            {
                "message": "Recommended box found.",
                "recommended_box": BoxSerializer(box).data,
            },
            status=status.HTTP_200_OK,
        )
