from django.contrib import admin
from apps.catalogos.cliente.models import Cliente

@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    search_fields = ['id', 'nombres']
    list_display = ['codigo', 'nombres', 'apellidos', 'genero', 'nacionalidad', 'telefono']

# Register your models here.
