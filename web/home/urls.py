from django.conf.urls import url
from django.contrib import admin

from home.views import GenerarCodigoProyecto

admin.autodiscover()

urlpatterns = [
    url(r'ver/codigo/(?P<id_proyecto>(\d*))/$', GenerarCodigoProyecto, name='ver_codigo'),
]
