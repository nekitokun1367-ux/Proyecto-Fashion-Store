from django.contrib import admin
from .models import Producto

@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'precio', 'estado', 'usuario')
    list_filter = ('estado', 'usuario')
    actions = ['aprobar_productos', 'rechazar_productos']

    def aprobar_productos(self, request, queryset):
        queryset.update(estado='aprobado')
    aprobar_productos.short_description = "Aprobar productos seleccionados"

    def rechazar_productos(self, request, queryset):
        queryset.update(estado='rechazado')
    rechazar_productos.short_description = "Rechazar productos seleccionados"