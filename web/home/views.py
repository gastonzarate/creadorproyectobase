from __future__ import absolute_import

from django.shortcuts import render

from home.models import Proyecto


def ListProyectos(request):
    return render(request,'lista_proyectos.html',{"proyectos":Proyecto.objects.all()})

def GenerarCodigoProyecto(request,id_proyecto):
    proyecto = Proyecto.objects.get(id_proyecto)
    proyecto.generar_modelo()
    proyecto.generar_codigo()
    return render(request,"codigo_proyecto.html",{"proyecto":proyecto})
