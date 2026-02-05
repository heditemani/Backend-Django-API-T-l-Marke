from django.db import models

class Modele(models.Model):

    nom = models.CharField(
        help_text="Nom du modéle"
        max_length=30
        
    )
