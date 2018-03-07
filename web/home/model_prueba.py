from django.db import models


class Perito(models.Model):
    nombre = models.CharField(max_length=256)
    email = models.EmailField()
    telefono = models.TextField(blank=True,null=True)

class Damnificado(models.Model):
    nombre = models.CharField(max_length=256)
    email = models.EmailField()
    telefono = models.TextField(blank=True, null=True)

class MarcaAuto(models.Model):
    nombre = models.CharField(max_length=256)

class ModeloAuto(models.Model):
    nombre = models.CharField(max_length=256)
    marca = models.ForeignKey(MarcaAuto)

class AutoDamnificado(models.Model):
    damnificado = models.ForeignKey(Damnificado)
    modelo_auto = models.ForeignKey(ModeloAuto)

class Siniestro(models.Model):
    numero = models.CharField()
    fecha = models.DateField(auto_now_add=True)
    auto = models.ForeignKey(AutoDamnificado)