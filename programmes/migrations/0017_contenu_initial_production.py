import json
import os
from pathlib import Path

from django.core.management.color import no_style
from django.db import migrations


def importer_contenu(apps, schema_editor):
    if os.environ.get("ACO_IMPORT_PUBLIC_CONTENT") != "1":
        return

    fixture = Path(__file__).resolve().parents[2] / "deploiement" / "contenu-public.json"
    contenus = json.loads(fixture.read_text(encoding="utf-8"))
    modeles = {
        f"programmes.{nom.lower()}": apps.get_model("programmes", nom)
        for nom in ("PageAPropos", "Programme", "Article", "Evenement")
    }
    base = schema_editor.connection.alias
    for entree in contenus:
        modeles[entree["model"]].objects.using(base).update_or_create(
            pk=entree["pk"], defaults=entree["fields"],
        )

    for instruction in schema_editor.connection.ops.sequence_reset_sql(no_style(), list(modeles.values())):
        schema_editor.execute(instruction)


class Migration(migrations.Migration):
    dependencies = [("programmes", "0016_stockage_photos")]
    operations = [migrations.RunPython(importer_contenu, migrations.RunPython.noop)]
