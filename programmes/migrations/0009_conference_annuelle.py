from django.db import migrations
from django.utils import timezone


def ajouter_conference(apps, schema_editor):
    Evenement = apps.get_model("programmes", "Evenement")
    titre = "Conférence annuelle ACO"
    date = "2027-04-24"
    description = (
        "Thème : « Briser le silence, comprendre pour mieux accompagner ».\n\n"
        "La conférence annuelle d’À Cœur Ouvert réunit le public et des professionnels "
        "pour échanger sur la santé mentale et le bien-être psychosocial. Au programme : "
        "interventions de professionnels, panels, témoignages et échanges avec le public."
    )
    Evenement.objects.using(schema_editor.connection.alias).get_or_create(
        slug="conference-annuelle-aco-2027",
        defaults={
            "titre": titre,
            "date": date,
            "description": description,
            "publie_le": timezone.now(),
            "publication": {
                "titre": titre,
                "date": date,
                "heure": "",
                "lieu": "",
                "description": description,
            },
        },
    )


class Migration(migrations.Migration):
    dependencies = [("programmes", "0008_evenement")]
    operations = [migrations.RunPython(ajouter_conference, migrations.RunPython.noop)]
