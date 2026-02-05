from django.db import models

class Vendeur(models.Model):

    pseudo = models.CharField(
        max_length=50,
        help_text="Pseudo du vendeur"
    )
    email = models.EmailField(
        max_length=254,
        null=True,
        blank=True,
        help_text="Email du vendeur",
        unique=True,
    )
    telephone = models.CharField(
        help_text="Numéro de téléphone",
        max_length=20,
        unique=True,
    )
    ville = models.CharField(
        help_text="Ville du vendeur",
        max_length=30,
        null=True,
        blank=True,
    )
    note_moyenne = models.DecimalField(
        help_text="note moyenne (0-5)",
        decimal_places=1,
        max_digits=2,
        default=0.0,
    )
    date_inscription = models.DateTimeField(
        help_text="Date d'inscription du vendeur",
        auto_now_add=True
    )

