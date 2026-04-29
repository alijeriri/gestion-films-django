"""Petit script pour insérer quelques données de démonstration."""
import os
import django
from datetime import date

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "gestion_films.settings")
django.setup()

from films.models import Categorie, Film  # noqa: E402

categories = {
    "Action": "Films d'action et d'aventure.",
    "Drame": "Films dramatiques.",
    "Science-Fiction": "Films de science-fiction et fantastique.",
    "Comédie": "Films comiques.",
    "Animation": "Films d'animation.",
}

cats = {}
for nom, desc in categories.items():
    obj, _ = Categorie.objects.get_or_create(nom=nom, defaults={"description": desc})
    cats[nom] = obj

films = [
    ("Inception", "Un voleur qui s'infiltre dans les rêves...", "Christopher Nolan", 148, date(2010, 7, 21), 8.8, "Science-Fiction"),
    ("Le Parrain", "L'histoire d'une famille mafieuse new-yorkaise.", "Francis Ford Coppola", 175, date(1972, 3, 24), 9.2, "Drame"),
    ("Interstellar", "Un voyage à travers les étoiles pour sauver l'humanité.", "Christopher Nolan", 169, date(2014, 11, 5), 8.6, "Science-Fiction"),
    ("Pulp Fiction", "Plusieurs histoires entremêlées dans Los Angeles.", "Quentin Tarantino", 154, date(1994, 10, 14), 8.9, "Drame"),
    ("Toy Story", "Les aventures de jouets qui prennent vie.", "John Lasseter", 81, date(1995, 11, 22), 8.3, "Animation"),
    ("The Dark Knight", "Batman affronte le Joker à Gotham.", "Christopher Nolan", 152, date(2008, 7, 18), 9.0, "Action"),
]

for titre, desc, real, duree, sortie, note, cat in films:
    Film.objects.get_or_create(
        titre=titre,
        defaults={
            "description": desc,
            "realisateur": real,
            "duree": duree,
            "date_sortie": sortie,
            "note": note,
            "categorie": cats.get(cat),
        },
    )

print(f"OK : {Categorie.objects.count()} catégories, {Film.objects.count()} films.")
