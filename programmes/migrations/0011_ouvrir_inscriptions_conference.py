from django.db import migrations


def ouvrir_inscriptions(apps, schema_editor):
    Evenement = apps.get_model("programmes", "Evenement")
    evenements = Evenement.objects.using(schema_editor.connection.alias)
    conference = evenements.filter(slug="conference-annuelle-aco-2027", publie_le__isnull=False).first()
    if conference is not None:
        conference.inscriptions_ouvertes = True
        conference.publication = {**conference.publication, "inscriptions_ouvertes": True}
        conference.save(using=schema_editor.connection.alias, update_fields=["inscriptions_ouvertes", "publication"])


class Migration(migrations.Migration):
    dependencies = [("programmes", "0010_inscriptions")]
    operations = [migrations.RunPython(ouvrir_inscriptions, migrations.RunPython.noop)]
