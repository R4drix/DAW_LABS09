from django.contrib import admin
from .models import Carrera, Curso, Estudiante

# Registramos los modelos para que Django los muestre en el panel /admin
admin.site.register(Carrera)
admin.site.register(Curso)
admin.site.register(Estudiante)

