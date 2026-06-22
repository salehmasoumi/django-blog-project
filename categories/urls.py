from django.urls import path
from . import views

app_name = "categories"

urlpatterns = [
    path("", views.category_list, name="category_list"),
    path("roots/", views.root_categories, name="root_categories"),
    path("<slug:slug>/", views.category_detail, name="category_detail"),
]
