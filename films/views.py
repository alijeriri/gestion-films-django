from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from .forms import CategorieForm, FilmForm, RegisterForm
from .models import Categorie, Film


def home(request):
    derniers_films = Film.objects.select_related("categorie").all()[:6]
    nb_films = Film.objects.count()
    nb_categories = Categorie.objects.count()
    return render(
        request,
        "films/home.html",
        {
            "derniers_films": derniers_films,
            "nb_films": nb_films,
            "nb_categories": nb_categories,
        },
    )


def film_list(request):
    query = request.GET.get("q", "").strip()
    categorie_id = request.GET.get("categorie", "")
    films = Film.objects.select_related("categorie").all()

    if query:
        films = films.filter(
            Q(titre__icontains=query)
            | Q(realisateur__icontains=query)
            | Q(description__icontains=query)
        )
    if categorie_id:
        films = films.filter(categorie_id=categorie_id)

    paginator = Paginator(films, 6)
    page_obj = paginator.get_page(request.GET.get("page"))

    return render(
        request,
        "films/film_list.html",
        {
            "page_obj": page_obj,
            "query": query,
            "categorie_id": categorie_id,
            "categories": Categorie.objects.all(),
        },
    )


def film_detail(request, pk):
    film = get_object_or_404(Film.objects.select_related("categorie"), pk=pk)
    return render(request, "films/film_detail.html", {"film": film})


@login_required
def film_create(request):
    if request.method == "POST":
        form = FilmForm(request.POST, request.FILES)
        if form.is_valid():
            film = form.save()
            messages.success(request, f"Le film « {film.titre} » a été ajouté.")
            return redirect("films:film_list")
    else:
        form = FilmForm()
    return render(request, "films/film_form.html", {"form": form, "titre_page": "Ajouter un film"})


@login_required
def film_update(request, pk):
    film = get_object_or_404(Film, pk=pk)
    if request.method == "POST":
        form = FilmForm(request.POST, request.FILES, instance=film)
        if form.is_valid():
            form.save()
            messages.success(request, f"Le film « {film.titre} » a été modifié.")
            return redirect("films:film_list")
    else:
        form = FilmForm(instance=film)
    return render(
        request,
        "films/film_form.html",
        {"form": form, "titre_page": f"Modifier : {film.titre}", "film": film},
    )


@login_required
def film_delete(request, pk):
    film = get_object_or_404(Film, pk=pk)
    if request.method == "POST":
        titre = film.titre
        film.delete()
        messages.success(request, f"Le film « {titre} » a été supprimé.")
        return redirect("films:film_list")
    return render(request, "films/film_confirm_delete.html", {"film": film})


@login_required
def categorie_list(request):
    categories = Categorie.objects.all()
    return render(request, "films/categorie_list.html", {"categories": categories})


@login_required
def categorie_create(request):
    if request.method == "POST":
        form = CategorieForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Catégorie ajoutée.")
            return redirect("films:categorie_list")
    else:
        form = CategorieForm()
    return render(
        request,
        "films/categorie_form.html",
        {"form": form, "titre_page": "Ajouter une catégorie"},
    )


def register(request):
    if request.user.is_authenticated:
        return redirect("films:film_list")
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Bienvenue ! Votre compte a été créé.")
            return redirect("films:film_list")
    else:
        form = RegisterForm()
    return render(request, "registration/register.html", {"form": form})
