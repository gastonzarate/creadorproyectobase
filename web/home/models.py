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
    nombre = models.CharField(max_length=256)
    models = models.TextField()
    codigo_home_index = models.Text(null=True, blank=True)
    para_admin = models.BooleanField(default=False)

    def __str__(self):
        return self.proyecto.__str__() + "-" + self.nombre

    def get_codigo_home_index(self):
        return get_template("html/home_index.html").render({'app':self})

    def es_para_admin(self):
        return self.para_admin

    def get_nombre_menu(self):
        return self.nombre

    def solo_hay_un_modelo_que_generar(self):
        return len(Modelo.objects.filter(app=self,no_se_generara=False))==1

    def get_nombre_presentacion(self):
        return self.nombre + "s"

    def get_modelos(self):
        return self.get_modelos()

    def get_unico_modelo(self):
        return Modelo.objects.get(app=self,no_se_generara=False)

    def generar_modelo(self):
        modelo_actual = None
        for linea in str(models).splitlines():
            if "class" in linea:
                nombre_modelo = linea.split()[1]
                modelo_actual = Modelo.objects.create(nombre=nombre_modelo)
            else:
                modelo_actual.agregar_atributo(linea)


class Modelo(models.Model):
    app = models.ForeignKey(App)
    nombre = models.CharField(max_length=256)
    para_admin = models.BooleanField(default=False)
    no_se_generara = models.BooleanField(default=False)
    codigo_ajax = models.Text(null=True, blank=True)

    def get_codigo_views(self):
        return get_template("py/views.txt").render({'modelo':self})

    def get_codigo_forms(self):
        return get_template("py/forms.txt").render({'modelo':self})

    def get_variables(self):
        return Variable.objects.filter(modelo=self)

    def es_para_admin(self):
        return self.para_admin

    def get_nombre_minuscula(self):
        return self.nombre.lower()

    def get_nombre_editar_html(self):
        return "editar_%s.html" % self.nombre.lower()

    def get_nombre_nuevo_html(self):
        return "nuevo_%s.html" % self.nombre.lower()

    def get_nombre_formulario(self):
        return "Formulario%s" % self.nombre.capitalize()

    def get_nombre_vista_lista(self):
        return "Lista%ss" % self.nombre.capitalize()

    def get_nombre_vista_eliminar(self):
        return "Eliminar%s" % self.nombre.capitalize()

    def get_nombre_vista_nuevo(self):
        return "Nuevo%s" % self.nombre.capitalize()

    def get_nombre_vista_editar(self):
        return "Editar%s" % self.nombre.capitalize()

    def get_nombre_block_index(self):
        return self.app.get_nombre() + '_' + self.nombre

    def get_name_url_editar(self):
        return "nuevo_"+self.get_nombre_minuscula()

    def get_name_url_nuevo(self):
        return "editar_"+self.get_nombre_minuscula()

    def get_name_url(self):
        return "lista_"+self.get_nombre_plural()

    def get_nombre_plural(self):
        return self.nombre.lower() + "s"

    def get_app(self):
        return self.app

    def agregar_atributo(self,linea):
        palabras_separadas_por_igual = linea.split("=")
        nombre_variable = palabras_separadas_por_igual[0].strip()
        tipo_separado_de_caracteristicas_por_parentesis = palabras_separadas_por_igual[1].split("()")
        tipo_variable_string = tipo_separado_de_caracteristicas_por_parentesis[0].strip().split(".")[1]
        tipo_variable = TipoVariable.objects.get(nombre=tipo_variable_string)
        caracteristicas_variable = tipo_separado_de_caracteristicas_por_parentesis[1]
        Variable.objects.create(nombre=nombre_variable,caracteristicas=caracteristicas_variable,tipo=tipo_variable,modelo=self)


class CodigoHtml(models.Model):
    app= models.ForeignKey(Modelo)
    codigo_html=models.TextField()
    nombre_archivo=models.CharField(max_length=256)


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
        return self.input.id!=1

    def get_input(self):
        return self.input

class Variable(models.Model):
    tipo = models.ForeignKey(TipoVariable)
    nombre = models.CharField(max_length=256)
    caracteristicas = models.CharField(max_length=256)
    modelo = models.ForeignKey(Modelo)
    no_se_mostrara = models.BooleanField(default=False)

    def __str__(self):
        return self.nombre

    def get_nombre_tabla(self):
        return self.nombre.capitalize()

    def get_nombre(self):
        return self.nombre

    def get_tipo(self):
        return self.tipo

    def tiene_widget(self):
        return self.tipo.tiene_widget()