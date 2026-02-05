from django.db import models

class Modele(models.Model):
    nom = models.CharField(
        help_text="Nom du modéle",
        max_length=50,
    )
    annee_sortie = models.IntegerField(
        help_text="Année de sortie",
        
    )
    prix_neuf = models.DecimalField(
        max_digits=7,
        decimal_places=3,
        help_text="Prix du télephone neuf en TND",
    )
    marque = models.ForeignKey(
        "marque.Marque",
        on_delete=models.CASCADE,
        help_text="Chaque modéle appartient à une marque"
    )