from django.urls import path
from . import views

urlpatterns = [
    path("addproducts/", views.AddProductAPI.as_view(), name="add-products"),
    path("getAllproducts/", views.GetAllProductsAPI.as_view(), name="get-all-products"),
    path(
        "getproduct/",
        views.GetProductAPI.as_view(),
        name="get-product",
    ),
]
