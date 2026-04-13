from django.urls import path

from . import views

urlpatterns = [
    path('', views.lista_estudiantes, name='lista_estudiantes'),
    path('aprobados/', views.lista_aprobados, name='lista_aprobados'),
    path('cambiar_estado/<int:estudiante_id>/', views.cambiar_estado, name='cambiar_estado'),
]
