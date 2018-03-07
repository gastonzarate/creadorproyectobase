from __future__ import absolute_import

from django.shortcuts import render

from home.models import Proyecto


def ListaProyectos(request):
    return render(request,'lista_proyectos.html',{"proyectos":Proyecto.objects.all()})

def GenerarCodigoProyecto(request,id_proyecto):
    proyecto = Proyecto.objects.get(id=id_proyecto)
    proyecto.generar_modelo()
    return render(request,"codigo_proyecto.html",{"proyecto":proyecto})
