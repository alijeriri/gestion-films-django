from django.db import models
from django.urls import reverse


class Categorie(models.Model):
    nom = models.CharField(max_length=80, unique=True)
    description = models.TextField(blank=True)

    class Meta:
        ordering = ["nom"]
        verbose_name = "Catégorie"
        verbose_name_plural = "Catégories"

    def __str__(self):
        return self.nom


class Film(models.Model):
    titre = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    realisateur = models.CharField(max_length=120)
    duree = models.PositiveIntegerField(help_text="Durée en minutes")
    date_sortie = models.DateField()
    note = models.DecimalField(max_digits=3, decimal_places=1, default=0)
    affiche = models.ImageField(upload_to="affiches/", blank=True, null=True)
    categorie = models.ForeignKey(
        Categorie,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="films",
    )
    cree_le = models.DateTimeField(auto_now_add=True)
    modifie_le = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-date_sortie", "titre"]

    def __str__(self):
        return self.titre

    def get_absolute_url(self):
        return reverse("films:film_detail", args=[self.pk])
