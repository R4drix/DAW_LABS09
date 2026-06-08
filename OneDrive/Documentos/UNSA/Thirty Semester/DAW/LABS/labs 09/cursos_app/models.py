from django.db import models


# =====================================================================
# 1. RELACIÓN DE UNO A MUCHOS (One To Many)
# =====================================================================
class Carrera(models.Model):
    nombre = models.CharField(max_length=100, verbose_name="Nombre de la Carrera")
    duracion_semestres = models.IntegerField(verbose_name="Duración en Semestres")

    def __str__(self):
        # Usamos f-string para asegurar que devuelva un 'str' puro de Python
        return f"{self.nombre}"


class Curso(models.Model):
    titulo = models.CharField(max_length=150, verbose_name="Título del Curso")
    codigo = models.CharField(
        max_length=10, unique=True, verbose_name="Código del Curso"
    )
    carrera = models.ForeignKey(
        Carrera, on_delete=models.CASCADE, related_name="cursos", verbose_name="Carrera"
    )

    def __str__(self):
        return f"{self.codigo} - {self.titulo}"


# =====================================================================
# 2. RELACIÓN MUCHOS A MUCHOS (Many To Many)
# =====================================================================
class Estudiante(models.Model):
    nombre = models.CharField(max_length=100, verbose_name="Nombres")
    apellido = models.CharField(max_length=100, verbose_name="Apellidos")
    email = models.EmailField(unique=True, verbose_name="Correo Electrónico")
    cursos = models.ManyToManyField(
        Curso, related_name="estudiantes", verbose_name="Cursos Inscritos"
    )

    def __str__(self):
        return f"{self.apellido}, {self.nombre}"
