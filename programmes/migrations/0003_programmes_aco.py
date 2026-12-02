from django.db import migrations
from django.utils import timezone


PROGRAMMES = [
    (
        "aco-dans-la-rue",
        "ACO dans la rue",
        "ACO va à la rencontre de la population dans les espaces publics pour "
        "ouvrir la discussion sur la santé mentale et le bien-être psychosocial. "
        "Le programme donne la parole aux citoyens et invite des professionnels "
        "à partager leurs connaissances.",
        [
            "Micro-trottoirs et questions-réponses avec la population",
            "Interviews et témoignages volontaires",
            "Capsules et campagnes de sensibilisation dans les espaces publics",
            "Interventions de professionnels",
        ],
    ),
    (
        "aco-medias",
        "ACO Médias",
        "ACO Médias produit et diffuse des contenus éducatifs sur la santé "
        "mentale, le bien-être psychosocial et le développement personnel. "
        "Les formats audio, vidéo et en direct permettent de partager des "
        "expériences et de toucher un public plus large.",
        [
            "Podcasts, émissions et capsules vidéo",
            "Interviews et témoignages",
            "Débats, directs et conférences en ligne",
            "Campagnes de sensibilisation et séries éducatives",
        ],
    ),
    (
        "conference-annuelle-aco",
        "Conférence annuelle ACO",
        "La conférence annuelle réunit le public, des professionnels et des "
        "acteurs de la société autour de la santé mentale et du bien-être "
        "psychosocial. Elle crée un espace de dialogue, de partage de "
        "connaissances et de mobilisation.\n\n"
        "Prochaine édition annoncée : 24 avril 2027.\n"
        "Thème : « Briser le silence, comprendre pour mieux accompagner ».",
        [
            "Conférences et interventions de professionnels",
            "Panels, témoignages et échanges avec le public",
            "Sensibilisation et mobilisation communautaire",
            "Présentation de ressources et de pistes d’orientation",
        ],
    ),
    (
        "aco-communaute",
        "ACO Communauté",
        "ACO Communauté propose des séances de sensibilisation dans le groupe "
        "WhatsApp d’À Cœur Ouvert. Les membres peuvent s’informer, poser leurs "
        "questions et partager leurs expériences dans un cadre respectueux.\n\n"
        "Les séances ont lieu les mardis, jeudis et dimanches à 20 h 30, "
        "heure de Kinshasa.",
        [
            "Séances thématiques et partage de contenus éducatifs",
            "Questions-réponses et échanges entre les membres",
            "Partages d’expériences volontaires",
            "Ressources et interventions ponctuelles de professionnels",
        ],
    ),
]


def ajouter_programmes(apps, schema_editor):
    Programme = apps.get_model("programmes", "Programme")
    programmes = Programme.objects.using(schema_editor.connection.alias)
    for slug, titre, description, activites in PROGRAMMES:
        programmes.get_or_create(
            slug=slug,
            defaults={
                "titre": titre,
                "description": description,
                "activites": "\n".join(activites),
                "publie_le": timezone.now(),
                "publication": {
                    "titre": titre,
                    "description": description,
                    "activites": activites,
                    "photo": "",
                    "alt": "",
                },
            },
        )


class Migration(migrations.Migration):
    dependencies = [("programmes", "0002_club_aco")]
    operations = [migrations.RunPython(ajouter_programmes, migrations.RunPython.noop)]
