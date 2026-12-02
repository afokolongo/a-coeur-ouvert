from django.db import models


class PageAPropos(models.Model):
    presentation = models.TextField("Présentation")
    mission = models.TextField()
    vision = models.TextField()
    valeurs = models.CharField(max_length=250)
    sante_mentale = models.TextField("Santé mentale")
    bien_etre = models.TextField("Bien-être psychosocial")
    developpement = models.TextField("Développement personnel")
    organisation = models.TextField()
    nom_initiatrice = models.CharField("Nom de l’initiatrice", max_length=140)
    biographie = models.TextField()
    cadre = models.TextField("Cadre d’intervention")

    class Meta:
        verbose_name = "Page À propos"
        verbose_name_plural = "Page À propos"

    def __str__(self):
        return "À propos d’À Cœur Ouvert"


class Article(models.Model):
    class Type(models.TextChoices):
        ACTUALITE = "actualite", "Actualité"
        RESSOURCE = "ressource", "Ressource"

    titre = models.CharField(max_length=140)
    slug = models.SlugField(unique=True)
    type = models.CharField(max_length=12, choices=Type.choices)
    resume = models.CharField("Résumé", max_length=300)
    texte = models.TextField()
    publication = models.JSONField(default=dict, editable=False)
    publie_le = models.DateTimeField(null=True, editable=False, verbose_name="Dernière publication")

    def __str__(self):
        return self.titre

    def contenu(self):
        return {
            "titre": self.titre,
            "type": self.type,
            "type_libelle": self.get_type_display(),
            "resume": self.resume,
            "texte": self.texte,
        }


class Evenement(models.Model):
    titre = models.CharField(max_length=140)
    slug = models.SlugField(unique=True)
    date = models.DateField("Date de l’événement")
    heure = models.TimeField("Heure de début (Kinshasa)", null=True, blank=True)
    lieu = models.CharField(max_length=200, blank=True)
    description = models.TextField()
    inscriptions_ouvertes = models.BooleanField("Inscriptions ouvertes", default=False)
    publication = models.JSONField(default=dict, editable=False)
    publie_le = models.DateTimeField(null=True, editable=False, verbose_name="Dernière publication")

    class Meta:
        verbose_name = "Événement"
        verbose_name_plural = "Événements"

    def __str__(self):
        return self.titre

    def contenu(self):
        return {
            "titre": self.titre,
            "date": self.date.isoformat(),
            "heure": self.heure.isoformat(timespec="minutes") if self.heure else "",
            "lieu": self.lieu,
            "description": self.description,
            "inscriptions_ouvertes": self.inscriptions_ouvertes,
        }


class Inscription(models.Model):
    evenement = models.ForeignKey(Evenement, on_delete=models.PROTECT, related_name="inscriptions")
    nom = models.CharField("Nom complet", max_length=140)
    email = models.EmailField("Adresse e-mail")
    cree_le = models.DateTimeField("Reçue le", auto_now_add=True)

    class Meta:
        ordering = ("-cree_le",)
        constraints = [
            models.UniqueConstraint(fields=("evenement", "email"), name="inscription_email_par_evenement"),
        ]

    def __str__(self):
        return self.nom


class MessageContact(models.Model):
    nom = models.CharField("Nom complet", max_length=140)
    email = models.EmailField("Adresse e-mail")
    objet = models.CharField(max_length=160)
    message = models.TextField(max_length=3000)
    recu_le = models.DateTimeField("Reçu le", auto_now_add=True)
    traite = models.BooleanField("Traité", default=False)

    class Meta:
        ordering = ("-recu_le", "-pk")
        verbose_name = "Message de contact"
        verbose_name_plural = "Messages de contact"

    def __str__(self):
        return self.objet


class CandidatureBenevolat(models.Model):
    class Modalite(models.TextChoices):
        DISTANCE = "distance", "À distance"
        PRESENTIEL = "presentiel", "En présentiel"
        LES_DEUX = "les_deux", "Les deux"

    class Statut(models.TextChoices):
        RECUE = "recue", "Reçue"
        EN_COURS = "en_cours", "En cours"
        TRAITEE = "traitee", "Traitée"

    nom = models.CharField("Nom complet", max_length=140)
    email = models.EmailField("Adresse e-mail")
    modalite = models.CharField("Type de bénévolat", max_length=12, choices=Modalite.choices)
    disponibilites = models.CharField("Disponibilités", max_length=250)
    contribution = models.TextField("Motivation et compétences", max_length=2000)
    recue_le = models.DateTimeField("Reçue le", auto_now_add=True)
    statut = models.CharField(max_length=10, choices=Statut.choices, default=Statut.RECUE)

    class Meta:
        ordering = ("-recue_le", "-pk")
        verbose_name = "Candidature au bénévolat"
        verbose_name_plural = "Candidatures au bénévolat"

    def __str__(self):
        return self.nom


class PropositionEngagement(models.Model):
    class Type(models.TextChoices):
        PARTENARIAT = "partenariat", "Partenariat"
        PARRAINAGE = "parrainage", "Parrainage"
        SOUTIEN = "soutien", "Soutien"

    type = models.CharField("Type de proposition", max_length=12, choices=Type.choices)
    nom = models.CharField("Nom complet", max_length=140)
    email = models.EmailField("Adresse e-mail")
    organisation = models.CharField(max_length=180, blank=True)
    proposition = models.TextField(max_length=3000)
    recue_le = models.DateTimeField("Reçue le", auto_now_add=True)
    statut = models.CharField(
        max_length=10,
        choices=CandidatureBenevolat.Statut.choices,
        default=CandidatureBenevolat.Statut.RECUE,
    )

    class Meta:
        ordering = ("-recue_le", "-pk")
        verbose_name = "Proposition d’engagement"
        verbose_name_plural = "Propositions d’engagement"

    def __str__(self):
        return f"{self.get_type_display()} · {self.nom}"


class FichierProgramme(models.Model):
    nom = models.CharField(max_length=255, primary_key=True)
    contenu = models.BinaryField(editable=False)


class Programme(models.Model):
    titre = models.CharField(max_length=140)
    slug = models.SlugField(unique=True)
    description = models.TextField()
    activites = models.TextField("Activités", help_text="Une activité par ligne.")
    photo = models.ImageField(upload_to="programmes/%Y/%m/", blank=True)
    texte_alternatif = models.CharField(max_length=200, blank=True)
    publication = models.JSONField(default=dict, editable=False)
    publie_le = models.DateTimeField(null=True, editable=False, verbose_name="Dernière publication")

    def __str__(self):
        return self.titre

    def contenu(self):
        return {"titre": self.titre, "description": self.description,
                "activites": self.activites.splitlines(), "photo": self.photo.url if self.photo else "",
                "alt": self.texte_alternatif}

