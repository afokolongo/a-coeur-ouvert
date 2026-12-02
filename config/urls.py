from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path
from programmes import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("sante/", views.sante, name="sante"),
    path("", views.accueil, name="accueil"),
    path("a-propos/", views.a_propos, name="a_propos"),
    path("agenda/", views.agenda, name="agenda"),
    path("agenda/<slug:slug>/", views.evenement, name="evenement"),
    path("apercu/evenements/<int:pk>/", views.apercu_evenement, name="apercu_evenement"),
    path("actualites-et-ressources/", views.articles, name="articles"),
    path("actualites-et-ressources/<slug:slug>/", views.article, name="article"),
    path("apercu/articles/<int:pk>/", views.apercu_article, name="apercu_article"),
    path("programmes/<slug:slug>/", views.programme, name="programme"),
    path("apercu/<int:pk>/", views.apercu, name="apercu"),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

if not settings.DEBUG:
    urlpatterns += [path("media/programmes/<path:nom>", views.photo_programme, name="photo_programme")]

