from django.urls import path
from .views import RecommendBoxAPI

urlpatterns = [
    path(
        "recommend-box/",
        RecommendBoxAPI.as_view(),
        name="recommend-box",
    ),
]
