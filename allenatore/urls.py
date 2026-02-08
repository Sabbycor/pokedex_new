from django.urls import path

from . import views

urlpatterns = [
    path("", views.allenatore_list_create, name="allenatore_list_create"),
    path("<uuid:id>/", views.allenatore_detail, name="allenatore_detail"),
]