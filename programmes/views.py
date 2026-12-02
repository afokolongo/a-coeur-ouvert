from datetime import date, time
from pathlib import PurePosixPath

from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth.decorators import permission_required
from django.core.files.storage import default_storage
from django.core.exceptions import SuspiciousFileOperation
from django.db import connection
from django.http import FileResponse, Http404, HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.utils import timezone
from django.views.decorators.cache import never_cache
from django.views.decorators.http import require_http_methods, require_safe

from .forms import BenevolatForm, ContactForm, InscriptionForm, PropositionEngagementForm
from .models import Article, Evenement, Inscription, PageAPropos, Programme, PropositionEngagement
from .stockage import TYPES_PHOTO


@require_safe
def sante(request):
    with connection.cursor() as curseur:
        curseur.execute("SELECT 1")
    return HttpResponse("OK", content_type="text/plain")


@never_cache
@require_safe
def photo_programme(request, nom):
    chemin = f"programmes/{nom}"
    extension = PurePosixPath(chemin).suffix.lower()
    if extension not in TYPES_PHOTO or ".." in chemin.split("/") or "\\" in chemin:
        raise Http404
    publiee = Programme.objects.filter(
        publie_le__isnull=False, publication__photo=default_storage.url(chemin)
    ).exists()
    if not publiee:
        privee = request.user.is_staff and request.user.has_perm("programmes.change_programme")
        if not privee or not Programme.objects.filter(photo=chemin).exists():
            raise Http404
    try:
        fichier = default_storage.open(chemin, "rb")
    except (FileNotFoundError, SuspiciousFileOperation):
        raise Http404 from None
    return FileResponse(fichier, content_type=TYPES_PHOTO[extension])

@require_http_methods(["GET", "HEAD", "POST"])
def accueil(request):
    envoi = request.POST.get("formulaire", "contact") if request.method == "POST" else None
    contact = ContactForm(request.POST if envoi == "contact" else None)
    benevolat = BenevolatForm(request.POST if envoi == "benevolat" else None, prefix="benevolat")
    if envoi == "contact" and contact.is_valid():
        contact.save()
        request.session["contact_envoye"] = True
        return redirect(reverse("accueil") + "#contact")
    if envoi == "benevolat" and benevolat.is_valid():
        benevolat.save()
        request.session["benevolat_envoye"] = True
        return redirect(reverse("accueil") + "#candidature-benevolat")

    proposition_envoyee = request.session.pop("proposition_envoyee", None)
    propositions = []
    for type_proposition in PropositionEngagement.Type:
        formulaire = PropositionEngagementForm(type_proposition, request.POST if envoi == type_proposition else None)
        if formulaire.is_bound and formulaire.is_valid():
            formulaire.save()
            request.session["proposition_envoyee"] = type_proposition.value
            return redirect(reverse("accueil") + f"#proposition-{type_proposition.value}")
        propositions.append({
            "type": type_proposition.value,
            "titre": type_proposition.label,
            "formulaire": formulaire,
            "confirmation": proposition_envoyee == type_proposition,
        })

    programmes = Programme.objects.filter(publie_le__isnull=False).order_by("pk")
    a_venir, _ = evenements_par_date()
    return render(request, "accueil.html", {
        "page_a_propos": PageAPropos.objects.first(),
        "programmes": programmes,
        "evenements": a_venir[:3],
        "publications": articles_publies()[:3],
        "contact": contact,
        "contact_envoye": request.session.pop("contact_envoye", False),
        "benevolat": benevolat,
        "benevolat_envoye": request.session.pop("benevolat_envoye", False),
        "propositions": propositions,
    })


def a_propos(request):
    page = PageAPropos.objects.first()
    if page is None:
        raise Http404
    return render(request, "a_propos.html", {"page": page})


def articles_publies():
    return Article.objects.filter(publie_le__isnull=False).order_by("-publie_le", "-pk")


def articles(request):
    publications = articles_publies()
    rubriques = [
        (titre, [article for article in publications if article.publication["type"] == type_article])
        for type_article, titre in (
            (Article.Type.ACTUALITE, "Actualités"),
            (Article.Type.RESSOURCE, "Ressources"),
        )
    ]
    return render(request, "articles.html", {"rubriques": rubriques})


def article(request, slug):
    publication = get_object_or_404(Article, slug=slug, publie_le__isnull=False)
    return render(request, "article.html", {"contenu": publication.publication})


@never_cache
@staff_member_required
@permission_required("programmes.change_article", raise_exception=True)
def apercu_article(request, pk):
    brouillon = get_object_or_404(Article, pk=pk)
    return render(request, "article.html", {"contenu": brouillon.contenu(), "brouillon": brouillon})


def contenu_evenement(publication):
    return {
        **publication,
        "date": date.fromisoformat(publication["date"]),
        "heure": time.fromisoformat(publication["heure"]) if publication["heure"] else None,
    }


def evenements_par_date():
    evenements = Evenement.objects.filter(publie_le__isnull=False)
    fiches = [
        {"slug": evenement.slug, **contenu_evenement(evenement.publication)}
        for evenement in evenements
    ]
    aujourd_hui = timezone.localdate()
    a_venir = sorted(
        (fiche for fiche in fiches if fiche["date"] >= aujourd_hui),
        key=lambda fiche: (fiche["date"], fiche["heure"] or time.max, fiche["titre"]),
    )
    passes = sorted(
        (fiche for fiche in fiches if fiche["date"] < aujourd_hui),
        key=lambda fiche: (fiche["date"], fiche["heure"] or time.min, fiche["titre"]),
        reverse=True,
    )
    return a_venir, passes


def agenda(request):
    a_venir, passes = evenements_par_date()
    return render(request, "agenda.html", {"a_venir": a_venir, "passes": passes})


@require_http_methods(["GET", "HEAD", "POST"])
def evenement(request, slug):
    objet = get_object_or_404(Evenement, slug=slug, publie_le__isnull=False)
    fiche = contenu_evenement(objet.publication)
    ouvert = fiche.get("inscriptions_ouvertes", False) and fiche["date"] >= timezone.localdate()
    formulaire = InscriptionForm(request.POST if request.method == "POST" else None) if ouvert else None

    if request.method == "POST":
        if formulaire is None:
            return render(request, "evenement.html", {"fiche": fiche}, status=403)
        if formulaire.is_valid():
            Inscription.objects.get_or_create(
                evenement=objet,
                email=formulaire.cleaned_data["email"],
                defaults={"nom": formulaire.cleaned_data["nom"]},
            )
            request.session["inscription_confirmee"] = objet.pk
            return redirect(reverse("evenement", args=[slug]) + "#inscription")

    confirmation = request.session.get("inscription_confirmee") == objet.pk
    if confirmation:
        del request.session["inscription_confirmee"]
    return render(request, "evenement.html", {
        "fiche": fiche,
        "formulaire": formulaire,
        "confirmation": confirmation,
    })


@never_cache
@staff_member_required
@permission_required("programmes.change_evenement", raise_exception=True)
def apercu_evenement(request, pk):
    objet = get_object_or_404(Evenement, pk=pk)
    return render(request, "evenement.html", {"fiche": contenu_evenement(objet.contenu()), "brouillon": objet})


def programme(request, slug):
    fiche = get_object_or_404(Programme, slug=slug, publie_le__isnull=False)
    return render(request, "programme.html", {"fiche": fiche.publication})

@never_cache
@staff_member_required
@permission_required("programmes.change_programme", raise_exception=True)
def apercu(request, pk):
    fiche = get_object_or_404(Programme, pk=pk)
    return render(request, "programme.html", {"fiche": fiche.contenu(), "brouillon": fiche})

