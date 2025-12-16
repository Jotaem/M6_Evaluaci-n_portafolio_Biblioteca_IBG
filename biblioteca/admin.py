from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.contrib.auth.models import User
from .models import Autor, Categoria, Libro, Prestamo


class AutorAdmin(admin.ModelAdmin):
    """Administrador personalizado para Autores"""
    list_display = ('nombre', 'fecha_creacion', 'fecha_actualizacion')
    search_fields = ('nombre',)
    list_filter = ('fecha_creacion',)
    readonly_fields = ('fecha_creacion', 'fecha_actualizacion')

    fieldsets = (
        ('Información del Autor', {
            'fields': ('nombre', 'biografia')
        }),
        ('Auditoría', {
            'fields': ('fecha_creacion', 'fecha_actualizacion'),
            'classes': ('collapse',)
        }),
    )


class CategoriaAdmin(admin.ModelAdmin):
    """Administrador personalizado para Categorías"""
    list_display = ('nombre', 'fecha_creacion')
    search_fields = ('nombre',)
    list_filter = ('nombre',)
    readonly_fields = ('fecha_creacion',)

    fieldsets = (
        ('Categoría', {
            'fields': ('nombre', 'descripcion')
        }),
        ('Auditoría', {
            'fields': ('fecha_creacion',),
            'classes': ('collapse',)
        }),
    )


class LibroAdmin(admin.ModelAdmin):
    """Administrador personalizado para Libros"""
    list_display = ('titulo', 'autor', 'codigo', 'categoria', 'stock', 'disponible', 'fecha_ingreso')
    search_fields = ('titulo', 'codigo', 'isbn', 'autor__nombre')
    list_filter = ('categoria', 'disponible', 'fecha_ingreso', 'autor')
    readonly_fields = ('fecha_ingreso', 'fecha_actualizacion')
    list_per_page = 25

    fieldsets = (
        ('Información del Libro', {
            'fields': ('titulo', 'autor', 'categoria', 'codigo', 'isbn')
        }),
        ('Inventario', {
            'fields': ('stock', 'disponible', 'descripcion')
        }),
        ('Auditoría', {
            'fields': ('fecha_ingreso', 'fecha_actualizacion'),
            'classes': ('collapse',)
        }),
    )

    def get_queryset(self, request):
        """Optimizar consultas"""
        queryset = super().get_queryset(request)
        return queryset.select_related('autor', 'categoria')


class PrestamoAdmin(admin.ModelAdmin):
    """Administrador personalizado para Préstamos"""
    list_display = ('libro', 'usuario', 'fecha_prestamo', 'fecha_devolucion_esperada', 'activo', 'esta_atrasado')
    search_fields = ('usuario__username', 'libro__titulo')
    list_filter = ('activo', 'fecha_prestamo', 'fecha_devolucion_esperada')
    readonly_fields = ('fecha_prestamo',)
    list_per_page = 25

    fieldsets = (
        ('Información del Préstamo', {
            'fields': ('usuario', 'libro', 'activo')
        }),
        ('Fechas', {
            'fields': ('fecha_prestamo', 'fecha_devolucion_esperada', 'fecha_devolucion_real')
        }),
    )

    def get_queryset(self, request):
        """Optimizar consultas"""
        queryset = super().get_queryset(request)
        return queryset.select_related('usuario', 'libro')

    def esta_atrasado(self, obj):
        """Mostrar si el préstamo está atrasado"""
        return obj.esta_atrasado
    esta_atrasado.boolean = True
    esta_atrasado.short_description = '¿Atrasado?'


# Registrar modelos en el admin
admin.site.register(Autor, AutorAdmin)
admin.site.register(Categoria, CategoriaAdmin)
admin.site.register(Libro, LibroAdmin)
admin.site.register(Prestamo, PrestamoAdmin)
