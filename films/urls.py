from django.urls import path

from . import views

app_name = "films"

urlpatterns = [
    path("", views.home, name="home"),
    path("films/", views.film_list, name="film_list"),
    path("films/ajouter/", views.film_create, name="film_create"),
    path("films/<int:pk>/", views.film_detail, name="film_detail"),
    path("films/<int:pk>/modifier/", views.film_update, name="film_update"),
    path("films/<int:pk>/supprimer/", views.film_delete, name="film_delete"),
    path("categories/", views.categorie_list, name="categorie_list"),
    path("categories/ajouter/", views.categorie_create, name="categorie_create"),
]
