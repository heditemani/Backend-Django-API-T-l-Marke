from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

class Note(models.Model):
    note = models.IntegerField(
        help_text="Note attribuée à l'annonce (1 à 5)",
        validators=[
            MinValueValidator(1),
            MaxValueValidator(5)
        ]
    )
    commentaire = models.TextField(
        help_text="Commentaire sur la transacttion",
        null=True,
        blank=True,
    )
    date_note = models.DateTimeField(
        auto_now_add=True,
        help_text="Date de la note",
    )
    vendeur = models.ForeignKey(
        'vendeur.Vendeur',
        on_delete=models.CASCADE,
        help_text="Chaque note est pour un vendeur"
    )