from django.urls import path

from . import views

urlpatterns = [
    path("", views.pokemon_list_create, name="pokemon_list_create"),
    path("<str:id>/", views.pokemon_detail, name="pokemon_detail"),
]