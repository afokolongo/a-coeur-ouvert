from django.db import migrations


def corriger_nom(apps, schema_editor):
    PageAPropos = apps.get_model("programmes", "PageAPropos")
    pages = PageAPropos.objects.using(schema_editor.connection.alias)
    for page in pages.filter(nom_initiatrice="Diane Muntu"):
        page.nom_initiatrice = "Diana Muntu"
        page.biographie = page.biographie.replace("Diane Muntu", "Diana Muntu")
        page.save(using=schema_editor.connection.alias, update_fields=["nom_initiatrice", "biographie"])


class Migration(migrations.Migration):
    dependencies = [("programmes", "0013_candidatures_benevolat")]
    operations = [migrations.RunPython(corriger_nom, migrations.RunPython.noop)]
