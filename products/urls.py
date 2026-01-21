from django.urls import path
from .views import product_list, others

urlpatterns = [
    path("product_list/", product_list),
    path("others/", others)
]