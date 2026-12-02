from pathlib import PurePosixPath
from uuid import uuid4

from django.conf import settings
from django.core.exceptions import ValidationError
from django.core.files.base import ContentFile
from django.core.files.storage import Storage
from django.utils.encoding import filepath_to_uri

TAILLE_PHOTO_MAX = 2 * 1024 * 1024
TYPES_PHOTO = {
    ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".png": "image/png",
    ".webp": "image/webp", ".gif": "image/gif", ".avif": "image/avif",
}


def verifier_photo(photo):
    if PurePosixPath(photo.name).suffix.lower() not in TYPES_PHOTO:
        raise ValidationError("Choisis une photo JPEG, PNG, WebP, GIF ou AVIF.")
    if photo.size > TAILLE_PHOTO_MAX:
        raise ValidationError("La photo doit peser au maximum 2 Mo.")


class StockagePhotos(Storage):
    """Conserve les photos en PostgreSQL sur un hébergement sans disque persistant."""

    def _open(self, name, mode="rb"):
        from .models import FichierProgramme

        try:
            contenu = FichierProgramme.objects.values_list("contenu", flat=True).get(pk=name)
        except FichierProgramme.DoesNotExist:
            raise FileNotFoundError(name) from None
        return ContentFile(bytes(contenu), name=name)

    def _save(self, name, content):
        from .models import FichierProgramme

        chemin = PurePosixPath(name)
        if chemin.suffix.lower() not in TYPES_PHOTO:
            raise ValidationError("Type de photo non pris en charge.")
        nom = str(chemin.with_name(f"{uuid4().hex}{chemin.suffix.lower()}"))
        donnees = content.read(TAILLE_PHOTO_MAX + 1)
        if len(donnees) > TAILLE_PHOTO_MAX:
            raise ValidationError("La photo doit peser au maximum 2 Mo.")
        FichierProgramme.objects.create(nom=nom, contenu=donnees)
        return nom

    def exists(self, name):
        from .models import FichierProgramme

        return FichierProgramme.objects.filter(pk=name).exists()

    def delete(self, name):
        from .models import FichierProgramme

        FichierProgramme.objects.filter(pk=name).delete()

    def size(self, name):
        with self.open(name) as fichier:
            return fichier.size

    def url(self, name):
        return settings.MEDIA_URL + filepath_to_uri(name)
