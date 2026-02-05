from django.db import models

class Commentaire(models.Model):
    contenu = models.TextField(
        help_text="Contenu du commentaire",
    )
    nom_auteur = models.CharField(
        max_length=100,
        help_text="Nom de l'auteur du commentaire",
    )
    date_creation = models.DateTimeField(
        auto_now_add=True,
        help_text="Date de commentaire",
    )
    annonce = models.ForeignKey(
        'annonce.Annonce',
        on_delete=models.CASCADE,
        help_text="chaque commentaire appartient à une annonce"
    ) 