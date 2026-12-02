from django.db import migrations
from django.utils import timezone


def ajouter_articles(apps, schema_editor):
    Article = apps.get_model("programmes", "Article")
    articles = Article.objects.using(schema_editor.connection.alias)
    contenus = [
        (
            "nos-cinq-programmes",
            "Découvrir les cinq programmes d’ACO",
            "actualite",
            "Actualité",
            "De la sensibilisation dans les espaces publics aux échanges sur WhatsApp, découvre les formats proposés par À Cœur Ouvert.",
            "ACO dans la rue va à la rencontre de la population. ACO Médias partage des contenus éducatifs en ligne, et Club ACO organise des discussions et des ateliers.\n\n"
            "La Conférence annuelle réunit le public et des intervenants autour de la santé mentale et du bien-être psychosocial. ACO Communauté prolonge les échanges dans le groupe WhatsApp.",
        ),
        (
            "ecoute-et-orientation",
            "L’écoute et l’orientation chez ACO",
            "ressource",
            "Ressource",
            "Comprendre ce que propose À Cœur Ouvert et dans quel cadre.",
            "L’écoute communautaire permet de parler de son expérience et d’être entendu avec respect. Les activités d’ACO donnent aussi accès à des informations et à des échanges sur la santé mentale et le bien-être psychosocial.\n\n"
            "ACO peut orienter une personne vers un professionnel qualifié. L’initiative ne pose pas de diagnostic, ne propose pas de psychothérapie et ne remplace pas une consultation auprès d’un professionnel de santé.",
        ),
    ]
    for slug, titre, type_article, libelle, resume, texte in contenus:
        contenu = {"titre": titre, "type": type_article, "resume": resume, "texte": texte}
        articles.get_or_create(
            slug=slug,
            defaults={
                **contenu,
                "publication": {**contenu, "type_libelle": libelle},
                "publie_le": timezone.now(),
            },
        )


class Migration(migrations.Migration):
    dependencies = [("programmes", "0006_article")]
    operations = [migrations.RunPython(ajouter_articles, migrations.RunPython.noop)]
