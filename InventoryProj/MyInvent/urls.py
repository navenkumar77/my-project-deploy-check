from django.urls import path
from . import views

urlpatterns = [
    path("", views.home_view, name="home"),
    path("products/create/", views.create_Product_view, name="create_product"),
    path("products/", views.product_list_view, name="product_list"),
    path(
        "products/update/<int:product_id>/",
        views.update_product_view,
        name="update_product",
    ),
    path(
        "products/delete/<int:product_id>/",
        views.delete_product_view,
        name="delete_product",
    ),
]
