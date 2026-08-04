from django.urls import path
from . import views

urlpatterns = [
    path("addbox/", views.AddBoxAPI.as_view(), name="add-box"),
    path("getallboxes/", views.GetAllBoxesAPI.as_view(), name="get-all-boxes"),
    path("getbox/", views.GetBoxAPI.as_view(), name="get-box"),
]
