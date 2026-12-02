from django.db import migrations


def ajouter_contenu(apps, schema_editor):
    PageAPropos = apps.get_model("programmes", "PageAPropos")
    PageAPropos.objects.using(schema_editor.connection.alias).get_or_create(
        pk=1,
        defaults={
            "presentation": "À Cœur Ouvert (ACO) est une initiative communautaire indépendante basée à Kinshasa. Elle ouvre des espaces de sensibilisation, d’écoute et de partage pour libérer la parole autour des difficultés psychologiques et lutter contre les préjugés.",
            "mission": "Promouvoir la santé mentale, le bien-être psychosocial et le développement personnel par la sensibilisation, l’éducation, l’écoute communautaire, le partage d’expériences et l’orientation vers des professionnels qualifiés.",
            "vision": "Contribuer à une société où la santé mentale fait partie du bien-être de chacun, où l’on peut parler librement, être écouté sans jugement et trouver une orientation adaptée.",
            "valeurs": "Bienveillance, respect, écoute, solidarité, confidentialité, engagement et inclusion.",
            "sante_mentale": "Mieux comprendre les difficultés psychologiques, parler du stress et des émotions, lutter contre les tabous et encourager la recherche d’aide.",
            "bien_etre": "Encourager des relations fondées sur le respect et la solidarité, notamment à travers la communication, l’écoute et le soutien communautaire.",
            "developpement": "Aider chacun à mieux se connaître, à renforcer son estime de soi et à développer ses compétences et son autonomie.",
            "organisation": "L’initiatrice porte la vision d’ACO. La coordination générale assure le suivi des activités et le lien entre les cinq départements : programmes et sensibilisation, communication et mobilisation, administration et partenariats, finance et trésorerie, projets et événementiel. L’écoute et l’orientation sont des fonctions communes à l’initiative.",
            "nom_initiatrice": "Diane Muntu",
            "biographie": "Diane Muntu a créé À Cœur Ouvert pour contribuer à libérer la parole sur les souffrances psychologiques et promouvoir une culture de l’écoute et de la bienveillance. Elle souhaite développer cette initiative en République démocratique du Congo, puis progressivement dans d’autres pays africains.",
            "cadre": "ACO fait de la sensibilisation, de l’écoute communautaire et de l’orientation. L’initiative ne pose pas de diagnostic, ne propose pas de psychothérapie et ne remplace pas une consultation auprès d’un professionnel de santé.",
        },
    )


class Migration(migrations.Migration):
    dependencies = [("programmes", "0004_page_a_propos")]
    operations = [migrations.RunPython(ajouter_contenu, migrations.RunPython.noop)]
