from django.urls import path
from . import views

urlpatterns = [
    path("createorder/", views.CreateOrderAPI.as_view(), name="create-order"),
    path("getallorder/", views.GetAllOrderAPI.as_view(), name="get-all-order"),
    path(
        "createorderitems/",
        views.CreateOrderItemsAPI.as_view(),
        name="create-order-items",
    ),
    path(
        "getallorderitems/",
        views.GetAllOrderItemsAPI.as_view(),
        name="get-all-order-items",
    ),
]
