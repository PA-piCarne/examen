from django.shortcuts import get_object_or_404, redirect, render

from .models import Estudiante


APRUEBA = lambda estudiante: estudiante.calificacion >= 7


def lista_estudiantes(request):
    estudiantes = Estudiante.objects.all().order_by('id')
    for estudiante in estudiantes:
        estado_automatico = APRUEBA(estudiante)
        if estudiante.aprovado != estado_automatico:
            estudiante.aprovado = estado_automatico
            estudiante.save(update_fields=['aprovado'])

    return render(
        request,
        'estudiantes/lista_estudiantes.html',
        {
            'titulo': 'Todos los estudiantes',
            'estudiantes': estudiantes,
        },
    )


def lista_aprobados(request):
    estudiantes = list(Estudiante.objects.all().order_by('id'))
    estudiantes_aprobados = list(filter(lambda s: s.calificacion >= 7, estudiantes))

    return render(
        request,
        'estudiantes/lista_estudiantes.html',
        {
            'titulo': 'Estudiantes aprobados',
            'estudiantes': estudiantes_aprobados,
        },
    )


def cambiar_estado(request, estudiante_id):
    estudiante = get_object_or_404(Estudiante, id=estudiante_id)
    estudiante.aprovado = not estudiante.aprovado
    estudiante.save(update_fields=['aprovado'])

    siguiente = request.POST.get('siguiente') or request.GET.get('siguiente')
    return redirect(siguiente or 'lista_estudiantes')
