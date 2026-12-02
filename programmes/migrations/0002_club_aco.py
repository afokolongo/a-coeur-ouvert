from django.db import migrations
from django.utils import timezone


def creer_club(apps, schema_editor):
    programme = apps.get_model("programmes", "Programme")
    titre = "Club ACO"
    description = "Club ACO est un espace de rencontre et d’échange destiné aux membres de notre communauté. Il favorise les discussions thématiques, le partage d’expériences et les rencontres avec des intervenants qualifiés."
    activites = ["Rencontres périodiques en présentiel", "Discussions thématiques", "Partages d’expériences", "Ateliers de développement personnel", "Interventions de spécialistes", "Activités éducatives et conviviales", "Rencontres communautaires"]
    programme.objects.using(schema_editor.connection.alias).get_or_create(
        slug="club-aco", defaults={
            "titre": titre, "description": description, "activites": "\n".join(activites),
            "publie_le": timezone.now(), "publication": {
                "titre": titre, "description": description, "activites": activites, "photo": "", "alt": "",
            },
        },
    )


class Migration(migrations.Migration):
    dependencies = [("programmes", "0001_initial")]
    operations = [migrations.RunPython(creer_club, migrations.RunPython.noop)]
