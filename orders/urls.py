from django.urls import path
from . import views

app_name = "orders"

urlpatterns = [
    path("reserve/", views.reserve_table, name="reserve_table"),
]