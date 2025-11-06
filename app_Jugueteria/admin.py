from django.contrib import admin
from django.utils.html import format_html
from .models import Sucursal, Cliente, Empleado

class SucursalAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre', 'ciudad', 'estado', 'thumbnail')
    readonly_fields = ('thumbnail',)

    def thumbnail(self, obj):
        if obj.imagen:
            return format_html('<img src="{}" style="max-width:120px;"/>', obj.imagen.url)
        return '-'
    thumbnail.short_description = 'Imagen'

admin.site.register(Sucursal, SucursalAdmin)
admin.site.register(Cliente)
admin.site.register(Empleado)
