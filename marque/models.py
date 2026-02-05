from django.db import models

class Marque(models.Model):

    nom = models.CharField(
        help_text="Nom du modéle",
        max_length=30,
        unique=True,
        primary_key=True
    )
    pays_origine = models.CharField(
        help_text="Pays d'origine",
        null=True, blank=True,
        max_length=50
    )
    logo_url= models.URLField(
        help_text="URL du logo (optionnel)",
        null=True,blank=True
    )