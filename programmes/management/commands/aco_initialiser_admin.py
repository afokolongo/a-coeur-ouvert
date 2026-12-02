import os

from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from django.core.management.base import BaseCommand, CommandError


class Command(BaseCommand):
    help = "Crée le premier compte administrateur à partir des variables de déploiement."

    def handle(self, *args, **options):
        Utilisateur = get_user_model()
        if Utilisateur.objects.filter(is_superuser=True).exists():
            return

        identifiant = os.environ.get("DJANGO_SUPERUSER_USERNAME")
        mot_de_passe = os.environ.get("DJANGO_SUPERUSER_PASSWORD")
        if not identifiant and not mot_de_passe:
            return
        if not identifiant or not mot_de_passe:
            raise CommandError("Renseigner les deux variables du premier compte administrateur.")
        if Utilisateur.objects.filter(username=identifiant).exists():
            raise CommandError("Cet identifiant est déjà utilisé.")

        utilisateur = Utilisateur(username=identifiant)
        try:
            utilisateur.full_clean(exclude=["password"])
            validate_password(mot_de_passe, utilisateur)
        except ValidationError as erreur:
            raise CommandError(" ".join(erreur.messages)) from None

        Utilisateur.objects.create_superuser(username=identifiant, password=mot_de_passe)
        self.stdout.write(self.style.SUCCESS("Premier compte administrateur créé."))
