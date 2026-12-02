from django.contrib import admin
from django.urls import reverse
from django.utils import timezone
from django.utils.html import format_html
from .forms import ProgrammeForm
from .models import (
    Article, CandidatureBenevolat, Evenement, Inscription, MessageContact,
    PageAPropos, Programme, PropositionEngagement,
)

admin.site.site_header = "À Cœur Ouvert · Administration"


@admin.register(PageAPropos)
class PageAProposAdmin(admin.ModelAdmin):
    fieldsets = (
        ("L’initiative", {"fields": ("presentation", "mission", "vision", "valeurs")}),
        ("Domaines d’intervention", {"fields": ("sante_mentale", "bien_etre", "developpement")}),
        ("Organisation", {"fields": ("organisation", "nom_initiatrice", "biographie")}),
        ("Cadre d’intervention", {"fields": ("cadre",)}),
    )

    def has_add_permission(self, request):
        return super().has_add_permission(request) and not PageAPropos.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False


class PublicationAdmin(admin.ModelAdmin):
    list_display = ("titre", "publie_le", "apercu")
    readonly_fields = ("apercu", "publie_le")
    prepopulated_fields = {"slug": ("titre",)}
    change_form_template = "admin/programme_form.html"

    def get_readonly_fields(self, request, obj=None):
        return self.readonly_fields + (("slug",) if obj and obj.publie_le else ())

    def get_prepopulated_fields(self, request, obj=None):
        return {} if obj and obj.publie_le else self.prepopulated_fields

    @admin.display(description="Aperçu du brouillon enregistré")
    def apercu(self, obj):
        if obj and obj.pk:
            url = reverse(self.apercu_url, args=[obj.pk])
            return format_html('<a href="{}">Voir le brouillon</a>', url)
        return "Enregistrer le brouillon pour le prévisualiser."

    def save_model(self, request, obj, form, change):
        super().save_model(request, obj, form, change)
        if "_publier" in request.POST:
            obj.publication = obj.contenu()
            obj.publie_le = timezone.now()
            obj.save(update_fields=["publication", "publie_le"])


@admin.register(Programme)
class ProgrammeAdmin(PublicationAdmin):
    apercu_url = "apercu"
    form = ProgrammeForm


@admin.register(Article)
class ArticleAdmin(PublicationAdmin):
    apercu_url = "apercu_article"
    list_display = ("titre", "type", "publie_le", "apercu")
    list_filter = ("type",)
    search_fields = ("titre", "resume")


@admin.register(Evenement)
class EvenementAdmin(PublicationAdmin):
    apercu_url = "apercu_evenement"
    list_display = ("titre", "date", "lieu", "publie_le", "apercu")
    ordering = ("-date",)
    search_fields = ("titre", "lieu")


@admin.register(Inscription)
class InscriptionAdmin(admin.ModelAdmin):
    list_display = ("nom", "email", "evenement", "cree_le")
    list_filter = ("evenement",)
    search_fields = ("nom", "email")
    readonly_fields = ("evenement", "nom", "email", "cree_le")

    def has_add_permission(self, request):
        return False


@admin.register(MessageContact)
class MessageContactAdmin(admin.ModelAdmin):
    list_display = ("objet", "nom", "recu_le", "traite")
    list_filter = ("traite",)
    search_fields = ("objet", "nom", "email")
    readonly_fields = ("nom", "email", "objet", "message", "recu_le")

    def has_add_permission(self, request):
        return False


@admin.register(CandidatureBenevolat)
class CandidatureBenevolatAdmin(admin.ModelAdmin):
    list_display = ("nom", "modalite", "recue_le", "statut")
    list_filter = ("statut", "modalite")
    search_fields = ("nom", "email")
    readonly_fields = ("nom", "email", "modalite", "disponibilites", "contribution", "recue_le")

    def has_add_permission(self, request):
        return False


@admin.register(PropositionEngagement)
class PropositionEngagementAdmin(admin.ModelAdmin):
    list_display = ("type", "nom", "organisation", "recue_le", "statut")
    list_filter = ("type", "statut")
    search_fields = ("nom", "email", "organisation")
    readonly_fields = ("type", "nom", "email", "organisation", "proposition", "recue_le")

    def has_add_permission(self, request):
        return False

