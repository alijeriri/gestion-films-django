from django.contrib import admin

from .models import Categorie, Film


@admin.register(Categorie)
class CategorieAdmin(admin.ModelAdmin):
    list_display = ("nom",)
    search_fields = ("nom",)


@admin.register(Film)
class FilmAdmin(admin.ModelAdmin):
    list_display = ("titre", "realisateur", "categorie", "date_sortie", "note")
    list_filter = ("categorie", "date_sortie")
    search_fields = ("titre", "realisateur")
    autocomplete_fields = ("categorie",)
