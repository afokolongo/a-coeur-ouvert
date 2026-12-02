# À Cœur Ouvert — Django

Application locale avec Django 5.2, SQLite et l’administration Django en français. Python 3.12 à 3.14 recommandé.

## Démarrage Windows

Dans ce dossier :

```powershell
py -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements.txt
.\.venv\Scripts\python manage.py migrate
.\.venv\Scripts\python manage.py createsuperuser
.\.venv\Scripts\python manage.py runserver
```

Ouvrir http://127.0.0.1:8000/admin/ puis Programmes → Club ACO. « Enregistrer et continuer les modifications » conserve le brouillon. « Voir le brouillon » ouvre son aperçu privé. « Enregistrer et publier sur le site » met à jour la fiche publique : http://127.0.0.1:8000/programmes/club-aco/.

La migration de données crée la première fiche publiée. Le contenu publié est conservé séparément des champs de travail. Le slug est verrouillé dans l’admin après publication pour préserver les liens. La base SQLite et le dossier media/ contiennent les données locales.

## Mise en ligne gratuite avec Render et Neon

Render exécute le site Django sur son offre Free. Neon Free fournit une base PostgreSQL pour les contenus, les formulaires et les photos importées depuis Django. Chaque photo importée est limitée à 2 Mo. Les fichiers ajoutés au code sont servis séparément par WhiteNoise.

1. Placer le code dans un dépôt GitHub, de préférence privé. Le paquet de déploiement exclut la base SQLite locale, les comptes et demandes reçues, l’environnement Python et les secrets.
2. Créer un projet Neon sur l’offre Free, idéalement dans la région de Francfort, et récupérer son URL PostgreSQL. La conserver dans le tableau de bord Render.
3. Dans Render, créer un Blueprint depuis le dépôt GitHub. Vérifier que le seul service déclaré est gratuit. Saisir DATABASE_URL, DJANGO_SUPERUSER_USERNAME et DJANGO_SUPERUSER_PASSWORD dans les champs prévus par Render. Choisir un mot de passe fort et réservé à ce site.
4. Une fois le site démarré, ouvrir l’adresse HTTPS indiquée par Render. Vérifier la connexion à /admin/. Retirer ensuite DJANGO_SUPERUSER_PASSWORD et DJANGO_SUPERUSER_USERNAME des variables Render. Le compte créé reste dans PostgreSQL.
5. Vérifier les formulaires avec des données de démonstration, puis retirer ces demandes depuis Django. Le domaine personnalisé est facultatif.

La migration initiale reprend une seule fois les contenus déjà publics. Les publications suivantes depuis Django s’affichent directement. Les changements de code sont déployés manuellement depuis Render. Après une période d’inactivité, le premier chargement peut prendre environ une minute. Surveiller les quotas des deux offres gratuites.
