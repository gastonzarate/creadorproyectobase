from django.db import models
from django.template.loader import get_template


class ProyectoBase():
    url = "https://github.com/ewallas/projectobase-tool"


class Proyecto(models.Model):
    nombre = models.CharField(max_length=256)
    fecha_creacion = models.DateField(auto_now_add=True)
    fecha_modificacion = models.DateField(auto_now=True)
    allowed_host = models.URLField()

    def __str__(self):
        return self.nombre

    def get_nombre(self):
        return self.nombre

    def get_fecha_creacion(self):
        return self.fecha_creacion

    def get_fecha_modificacion(self):
        return self.fecha_modificacion

    def get_allowed_host(self):
        return self.allowed_host

    def generar_modelo(self):
        for app in self.get_apps():
            app.generar_modelo()

    def generar_codigo(self):
        for app in self.get_apps():
            app.generar_codigo()

    def get_apps(self):
        return App.objects.filter(proyecto=self)


class App(models.Model):
    proyecto = models.ForeignKey(Proyecto)
    para_admin = models.BooleanField(default=False)
    nombre = models.CharField(max_length=256)
    models = models.TextField()

    def __str__(self):
        return self.proyecto.__str__() + "-" + self.nombre

    def get_codigo_home_index(self):
        return get_template("html/home_index.html").render({'app': self})

    def get_codigo_views(self):
        return get_template("py/views_app.txt").render({'app': self})

    def get_codigo_models(self):
        return get_template("py/models_app.txt").render({'app': self})

    def get_codigo_ajax(self):
        return get_template("py/ajax_app.txt").render({'app': self})

    def get_codigo_forms(self):
        return get_template("py/forms_app.txt").render({'app': self})

    def get_codigo_urls(self):
        return get_template("py/urls_app.txt").render({'app': self})

    def get_nombre(self):
        return self.nombre

    def get_nombre_minuscula(self):
        return self.nombre.lower()

    def es_para_admin(self):
        return self.para_admin

    def get_nombre_menu(self):
        return self.nombre.lower()

    def solo_hay_un_modelo_que_generar(self):
        return len(Modelo.objects.filter(app=self, no_generar=False)) == 1

    def get_nombre_presentacion(self):
        return self.nombre + "s"

    def get_modelos(self):
        return Modelo.objects.filter(app=self)

    def get_unico_modelo(self):
        return Modelo.objects.get(app=self, no_generar=False)

    def eliminar_modelos(self):
        Modelo.objects.filter(app=self).delete()

    def generar_modelo(self):
        modelo_actual = None
        self.eliminar_modelos()
        diccionario_modelos = {}
        for linea in str(self.models).splitlines():
            if "class" in linea:
                nombre_modelo = linea.split()[1].split("(")[0]
                modelo_actual = Modelo.objects.create(app=self,nombre=nombre_modelo)
                diccionario_modelos[nombre_modelo]=modelo_actual
            elif "=" in linea:
                modelo_actual.agregar_atributo(linea,diccionario_modelos)



class Modelo(models.Model):
    app = models.ForeignKey(App)
    nombre = models.CharField(max_length=256)
    para_admin = models.BooleanField(default=False)
    no_generar = models.BooleanField(default=False)

    def __str__(self):
        return self.nombre + "-" + str(self.app)

    def get_nombre(self):
        return self.nombre

    def get_modelo_padre_detalle(self):
        for modelo in self.app.get_modelos():
            if modelo.get_nombre() != self.nombre() and modelo.get_nombre() in self.get_nombre():
                return modelo

    def es_detalle(self):
        return "detalle" in self.nombre.lower()

    def get_codigo_editar(self):
        return get_template("html/editar.html").render({'modelo': self})

    def get_codigo_detalle(self):
        return get_template("html/detalle.html").render({'modelo': self})

    def get_codigo_nuevo(self):
        return get_template("html/nuevo.html").render({'modelo': self})

    def get_codigo_lista(self):
        return get_template("html/lista.html").render({'modelo': self})

    def no_se_debe_generar(self):
        return self.no_generar

    def get_variables(self):
        return Variable.objects.filter(modelo=self)

    def es_para_admin(self):
        return self.para_admin or self.app.es_para_admin()

    def get_nombre_minuscula(self):
        return self.nombre.lower()

    def get_nombre_editar_html(self):
        return "editar_%s.html" % self.nombre.lower()

    def get_nombre_nuevo_html(self):
        return "nuevo_%s.html" % self.nombre.lower()

    def get_nombre_nuevo_html(self):
        return "%s.html" % self.nombre.lower()

    def get_nombre_formulario(self):
        return "Formulario%s" % self.nombre.capitalize()

    def get_nombre_vista_lista(self):
        return "Lista%ss" % self.nombre.capitalize()

    def get_nombre_vista_eliminar(self):
        return "Eliminar%s" % self.nombre.capitalize()

    def get_nombre_vista_detalle(self):
        return "%s" % self.nombre.lower()

    def get_nombre_vista_ajax_nuevo(self):
        return "ajax_nuevo_%s" % self.nombre.lower()

    def get_nombre_vista_ajax_buscar(self):
        return "ajax_buscar_%s" % self.nombre.lower()

    def get_nombre_vista_nuevo(self):
        return "Nuevo%s" % self.nombre.capitalize()

    def get_nombre_vista_editar(self):
        return "Editar%s" % self.nombre.capitalize()

    def get_nombre_formulario_ajax(self):
        return "form_%s" % self.nombre.lower()

    def get_nombre_block_index(self):
        return self.app.get_nombre() + '_' + self.nombre

    def get_name_url_editar(self):
        return "editar_" + self.get_nombre_minuscula()

    def get_name_url_eliminar(self):
        return "ajax_eliminar_" + self.get_nombre_minuscula()

    def get_name_url_nuevo(self):
        return "nuevo_" + self.get_nombre_minuscula()

    def get_name_url_ajax_nuevo(self):
        return "ajax_nuevo_%s" % self.get_nombre_minuscula()

    def get_name_url_ajax_agregar_detalle(self):
        return "ajax_agregar_detalle_%s" % self.get_nombre_minuscula()

    def get_name_url_ajax_buscar(self):
        return "ajax_buscar_%s" % (self.get_nombre_minuscula())

    def get_name_url(self):
        return "lista_" + self.get_nombre_plural()

    def get_nombre_plural(self):
        return self.nombre.lower() + "s"

    def get_app(self):
        return self.app

    def tiene_hijos(self):
        for variable in self.get_variables():
            if variable.es_foreignkey():
                return True
        return False

    def cantidad_hijos(self):
        return self.contar_hijos(self)

    def get_variables_foreignkey(self):
        return Variable.objects.filter(modelo=self,tipo__id=28)

    def tiene_hijos_en_foreignkey(self):
        for variable in self.get_variables_foreignkey():
            if variable.get_modelo_foreignkey().tiene_hijos():
                return True
        return False

    def contar_hijos(self,modelo):
        cantidad = 0
        for variable in modelo.get_variables_foreignkey():
            if variable.get_modelo_foreignkey():
                cantidad+= self.contar_hijos(variable.get_modelo_foreignkey())
            cantidad+=1
        return cantidad

    def hijos_organizados(self):
        lista_hijos = []
        for variable in self.get_variables_foreignkey():
            lista_hijos.append((variable.get_modelo_foreignkey().cantidad_hijos(),variable.get_modelo_foreignkey()))
        lista_hijos.sort(key=lambda hijo: hijo[0])
        return [lista[1] for lista in lista_hijos ]

    def agregar_atributo(self, linea,diccionario_modelos):
        palabras_separadas_por_igual = linea.split("=")
        nombre_variable = palabras_separadas_por_igual[0].strip()

        resto = "=".join([palabras_separadas_por_igual[i] if i>0 else "" for i in range(0,len(palabras_separadas_por_igual))])
        tipo_separado_de_caracteristicas_por_punto = resto.split(".")[1].split("(")
        tipo_variable_string = tipo_separado_de_caracteristicas_por_punto[0]
        caracteristicas_variable = tipo_separado_de_caracteristicas_por_punto[1].replace(")","")

        tipo_variable = TipoVariable.objects.get(nombre=tipo_variable_string)

        variable = Variable.objects.create(nombre=nombre_variable, caracteristicas=caracteristicas_variable, tipo=tipo_variable,
                                modelo=self)
        if variable.get_tipo().es_foreignkey():
            variable.set_modelo(diccionario_modelos.get(variable.get_caracteristicas()))
        return variable


class InputVariable(models.Model):
    nombre = models.CharField(max_length=256)

    def __str__(self):
        return self.nombre

    def get_nombre(self):
        return self.nombre


class TipoVariable(models.Model):
    nombre = models.CharField(max_length=256)
    input = models.ForeignKey(InputVariable)

    def __str__(self):
        return self.nombre

    def get_nombre(self):
        return self.nombre

    def tiene_widget(self):
        return self.input.id != 1

    def get_input(self):
        return self.input

    def es_foreignkey(self):
        return self.id == 28


class Variable(models.Model):
    tipo = models.ForeignKey(TipoVariable)
    nombre = models.CharField(max_length=256)
    caracteristicas = models.CharField(max_length=256)
    modelo = models.ForeignKey(Modelo, null=True,blank=True)
    modelo_foreingkey = models.ForeignKey(Modelo,related_name="f", null=True,blank=True)
    no_se_mostrara = models.BooleanField(default=False)

    def __str__(self):
        return self.nombre

    def get_nombre_tabla(self):
        return self.nombre.capitalize()

    def get_modelo_foreignkey(self):
        return self.modelo_foreingkey

    def es_foreignkey(self):
        return self.tipo.es_foreignkey()

    def get_modelo_foreignkey(self):
        return self.modelo_foreingkey

    def set_modelo(self,modelo):
        self.modelo_foreingkey = modelo
        self.save()

    def get_modelo(self):
        return self.modelo

    def get_nombre(self):
        return self.nombre

    def get_caracteristicas(self):
        return self.caracteristicas

    def get_tipo(self):
        return self.tipo

    def tiene_widget(self):
        return self.tipo.tiene_widget()
