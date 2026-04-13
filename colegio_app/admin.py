from django.contrib import admin

from .models import Estudiante


@admin.register(Estudiante)
class EstudianteAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'calificacion', 'aprovado')
    search_fields = ('nombre',)
    list_filter = ('aprovado',)
