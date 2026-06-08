from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("curso/<int:curso_id>/pdf/", views.generar_pdf_curso, name="generar_pdf"),
    path("enviar-email/", views.enviar_reporte_email, name="enviar_email"),
]
