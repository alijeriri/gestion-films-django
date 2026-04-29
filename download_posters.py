"""Télécharge les vraies affiches des films depuis le CDN public TMDb."""
import os
import urllib.request
import django
from django.core.files.base import ContentFile

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "gestion_films.settings")
django.setup()

from films.models import Film  # noqa: E402

TMDB_BASE = "https://image.tmdb.org/t/p/w500"

POSTERS = {
    "Inception": "/9gk7adHYeDvHkCSEqAvQNLV5Uge.jpg",
    "Le Parrain": "/3bhkrj58Vtu7enYsRolD1fZdja1.jpg",
    "Interstellar": "/gEU2QniE6E77NI6lCU6MxlNBvIx.jpg",
    "Pulp Fiction": "/d5iIlFn5s0ImszYzBPb8JPIfbXD.jpg",
    "Toy Story": "/uXDfjJbdP4ijW5hWSBrPrlKpxab.jpg",
    "The Dark Knight": "/qJ2tW6WMUDux911r6m7haRef0WH.jpg",
}


def download(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return resp.read()


def main():
    for film in Film.objects.all():
        path = POSTERS.get(film.titre)
        if not path:
            print(f"  ! aucune affiche connue pour {film.titre}")
            continue
        url = TMDB_BASE + path
        try:
            data = download(url)
        except Exception as exc:
            print(f"  ! échec {film.titre} : {exc}")
            continue
        safe = "".join(c if c.isalnum() else "_" for c in film.titre.lower())
        if film.affiche:
            film.affiche.delete(save=False)
        film.affiche.save(f"{safe}.jpg", ContentFile(data), save=True)
        print(f"  → {film.titre} : {len(data) // 1024} Ko")
    print("Terminé.")


if __name__ == "__main__":
    main()
