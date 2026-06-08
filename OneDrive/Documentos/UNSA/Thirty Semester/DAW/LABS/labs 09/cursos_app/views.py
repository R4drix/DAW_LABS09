from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse
from django.core.mail import send_mail
from django.template.loader import get_template
from xhtml2pdf import pisa
from .models import Carrera, Curso, Estudiante


# Listar los datos en la página principal
def index(request):
    carreras = Carrera.objects.all()
    cursos = Curso.objects.all()
    estudiantes = Estudiante.objects.all()

    context = {"carreras": carreras, "cursos": cursos, "estudiantes": estudiantes}
    return render(request, "cursos_app/index.html", context)


# Renderizar la plantilla HTML directa a un archivo PDF
def generar_pdf_curso(request, curso_id):
    curso = get_object_or_404(Curso, pk=curso_id)
    estudiantes = curso.estudiantes.all()  # Consulta Many to Many

    template_path = "cursos_app/pdf_template.html"
    context = {"curso": curso, "estudiantes": estudiantes}

    response = HttpResponse(content_type="application/pdf")
    response["Content-Disposition"] = (
        f'attachment; filename="reporte_curso_{curso.codigo}.pdf"'
    )

    template = get_template(template_path)
    html = template.render(context)

    # Generación del PDF binario
    pisa_status = pisa.CreatePDF(html, dest=response)
    if pisa_status.err:
        return HttpResponse("Hubo un error al generar el PDF", status=500)
    return response


# Enviar correo de prueba por consola
def enviar_reporte_email(request):
    try:
        send_mail(
            subject="Confirmación de Registro - Sistema Académico Lab 09",
            message="Hola, este es un correo automatizado de prueba de Django.",
            from_email="webmaster@sistema.com",
            recipient_list=["estudiante_prueba@unsa.edu.pe"],
            fail_silently=False,
        )
        return HttpResponse(
            "<h1>Email enviado exitosamente. Revisa la consola de tu terminal.</h1>"
        )
    except Exception as e:
        return HttpResponse(f"Error al enviar el email: {str(e)}")
