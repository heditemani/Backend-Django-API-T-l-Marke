from django.db import models

class Annonce(models.Model):

    class EtatChoices(models.TextChoices):
        NEUF = 'NEUF', 'Neuf'
        TRES_BON_ETAT = 'TRES_BON_ETAT', 'Trés bon état'
        BON_ETAT = 'BON_ETAT', 'Bon état'

    title = models.CharField(
        max_length=200,
        help_text="Titre accrocheur de l'annonce"
    )
    description = models.TextField(
        help_text="Description détaillée de telephone",
        null=True,
        blank=True
    )
    prix = models.DecimalField(
        max_digits=7,
        decimal_places=3,
        help_text="Prix demandée en TND",
        default=0.000,
    )
    etat = models.CharField(
        max_length=20,
        choices=EtatChoices.choices,
        default=EtatChoices.BON_ETAT,
        help_text="État du telephone",
    )
    est_active = models.BooleanField(
        default=True,
        help_text="Annonce active ou archivée"
    )
    date_publication = models.DateTimeField(
        auto_now_add=True,
        help_text="Date de publication"
    )
    modele = models.ForeignKey(
        'modele.Modele',
        on_delete=models.CASCADE,
        help_text="Chaque annonce vend un modéle"
    )
    vendeur = models.ForeignKey(
        'vendeur.Vendeur',
        on_delete=models.CASCADE,
        help_text="Chaque annonce appartient à un vendeur"
    )

