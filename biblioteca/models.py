from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator

# Opciones para tipos de libros
TIPO_CHOICES = [
    ('Crecimiento', 'Crecimiento'),
    ('Matrimonio', 'Matrimonio'),
    ('Cosmovisión', 'Cosmovisión'),
    ('Apologética', 'Apologética'),
    ('Crianza', 'Crianza'),
    ('Ministerial', 'Ministerial'),
    ('Estudio Bíblico', 'Estudio Bíblico'),
    ('Niños', 'Niños'),
    ('Teología', 'Teología'),
    ('Devocional', 'Devocional'),
    ('Historia', 'Historia'),
    ('Filosofía y Ciencia', 'Filosofía y Ciencia'),
    ('Consejería', 'Consejería'),
    ('Discipulado', 'Discipulado'),
    ('Novelas', 'Novelas'),
    ('Escatología', 'Escatología'),
    ('Contemporáneos', 'Contemporáneos'),
    ('Varios', 'Varios'),
]


class Autor(models.Model):
    """Modelo para almacenar información de autores"""
    nombre = models.CharField(max_length=200, unique=True)
    biografia = models.TextField(blank=True, null=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_actualizacion = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['nombre']
        verbose_name = 'Autor'
        verbose_name_plural = 'Autores'

    def __str__(self):
        return self.nombre


class Categoria(models.Model):
    """Modelo para categorizar libros"""
    nombre = models.CharField(max_length=100, choices=TIPO_CHOICES, unique=True)
    descripcion = models.TextField(blank=True, null=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['nombre']
        verbose_name = 'Categoría'
        verbose_name_plural = 'Categorías'

    def __str__(self):
        return self.nombre


class Libro(models.Model):
    """Modelo principal para libros de la biblioteca"""
    titulo = models.CharField(max_length=300)
    autor = models.ForeignKey(Autor, on_delete=models.PROTECT, related_name='libros')
    codigo = models.CharField(max_length=50, unique=True)
    isbn = models.CharField(max_length=50, blank=True, null=True)
    categoria = models.ForeignKey(Categoria, on_delete=models.SET_NULL, null=True, related_name='libros')
    stock = models.IntegerField(default=1, validators=[MinValueValidator(0)])
    disponible = models.BooleanField(default=True)
    descripcion = models.TextField(blank=True, null=True)
    fecha_ingreso = models.DateTimeField(auto_now_add=True)
    fecha_actualizacion = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-fecha_ingreso']
        indexes = [
            models.Index(fields=['titulo']),
            models.Index(fields=['categoria']),
            models.Index(fields=['autor']),
        ]
        verbose_name = 'Libro'
        verbose_name_plural = 'Libros'

    def __str__(self):
        return f"{self.titulo} - {self.autor.nombre}"

    @property
    def puede_prestarse(self):
        """Verifica si hay stock disponible"""
        return self.stock > 0 and self.disponible


class Prestamo(models.Model):
    """Modelo para registrar préstamos de libros"""
    usuario = models.ForeignKey(User, on_delete=models.CASCADE, related_name='prestamos')
    libro = models.ForeignKey(Libro, on_delete=models.CASCADE, related_name='prestamos')
    fecha_prestamo = models.DateTimeField(auto_now_add=True)
    fecha_devolucion_esperada = models.DateField()
    fecha_devolucion_real = models.DateField(blank=True, null=True)
    activo = models.BooleanField(default=True)

    class Meta:
        ordering = ['-fecha_prestamo']
        verbose_name = 'Préstamo'
        verbose_name_plural = 'Préstamos'

    def __str__(self):
        return f"Préstamo: {self.libro.titulo} - {self.usuario.username}"

    @property
    def esta_atrasado(self):
        """Verifica si el préstamo está atrasado"""
        from datetime import date
        if self.activo and self.fecha_devolucion_real is None:
            return date.today() > self.fecha_devolucion_esperada
        return False
