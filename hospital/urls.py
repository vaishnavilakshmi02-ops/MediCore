from django.urls import path
from . import views

urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("<str:section>/", views.listing, name="listing"),
    path("<str:section>/add/", views.create, name="create"),
    path("<str:section>/<int:pk>/delete/", views.delete, name="delete"),
]
