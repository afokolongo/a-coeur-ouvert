from django import forms
from django.core.files.uploadedfile import UploadedFile

from .models import CandidatureBenevolat, Inscription, MessageContact, Programme, PropositionEngagement
from .stockage import verifier_photo


class ProgrammeForm(forms.ModelForm):
    class Meta:
        model = Programme
        fields = "__all__"

    def clean_photo(self):
        photo = self.cleaned_data["photo"]
        if isinstance(photo, UploadedFile):
            verifier_photo(photo)
        return photo


class ContactForm(forms.ModelForm):
    class Meta:
        model = MessageContact
        fields = ("nom", "email", "objet", "message")
        widgets = {
            "nom": forms.TextInput(attrs={"autocomplete": "name"}),
            "email": forms.EmailInput(attrs={"autocomplete": "email"}),
            "message": forms.Textarea(attrs={"rows": 5}),
        }


class BenevolatForm(forms.ModelForm):
    class Meta:
        model = CandidatureBenevolat
        fields = ("nom", "email", "modalite", "disponibilites", "contribution")
        widgets = {
            "nom": forms.TextInput(attrs={"autocomplete": "name"}),
            "email": forms.EmailInput(attrs={"autocomplete": "email"}),
            "contribution": forms.Textarea(attrs={"rows": 4}),
        }


class PropositionEngagementForm(forms.ModelForm):
    libelles = {
        PropositionEngagement.Type.PARTENARIAT: "Projet ou collaboration proposée",
        PropositionEngagement.Type.PARRAINAGE: "Parrainage ou accompagnement proposé",
        PropositionEngagement.Type.SOUTIEN: "Aide que tu souhaites apporter",
    }

    class Meta:
        model = PropositionEngagement
        fields = ("nom", "email", "organisation", "proposition")
        labels = {"organisation": "Organisation (facultatif)"}
        widgets = {
            "nom": forms.TextInput(attrs={"autocomplete": "name"}),
            "email": forms.EmailInput(attrs={"autocomplete": "email"}),
            "organisation": forms.TextInput(attrs={"autocomplete": "organization"}),
            "proposition": forms.Textarea(attrs={"rows": 4}),
        }

    def __init__(self, type_proposition, data=None):
        super().__init__(data, instance=PropositionEngagement(type=type_proposition), prefix=type_proposition)
        self.fields["proposition"].label = self.libelles[type_proposition]


class InscriptionForm(forms.ModelForm):
    class Meta:
        model = Inscription
        fields = ("nom", "email")
        widgets = {
            "nom": forms.TextInput(attrs={"autocomplete": "name"}),
            "email": forms.EmailInput(attrs={"autocomplete": "email"}),
        }

    def clean_email(self):
        return self.cleaned_data["email"].lower()
