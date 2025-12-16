from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import ListView, DetailView, CreateView, UpdateView
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib import messages
from django.db.models import Q
from datetime import timedelta
from django.utils import timezone

from .models import Libro, Autor, Categoria, Prestamo
from .forms import (
    BusquedaLibroForm, RegistroUsuarioForm, 
    PrestamLibroForm, ActualizarPerfilForm
)


class IndexView(ListView):
    """Vista principal con estadísticas de la biblioteca"""
    model = Libro
    template_name = 'biblioteca/index.html'
    context_object_name = 'libros_recientes'
    paginate_by = 6

    def get_queryset(self):
        return Libro.objects.select_related('autor', 'categoria').order_by('-fecha_ingreso')[:6]

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['total_libros'] = Libro.objects.count()
        context['total_autores'] = Autor.objects.count()
        context['total_categorias'] = Categoria.objects.count()
        context['libros_disponibles'] = Libro.objects.filter(disponible=True, stock__gt=0).count()
        return context


class ListaLibrosView(ListView):
    """Vista para listar todos los libros con búsqueda y filtrado"""
    model = Libro
    template_name = 'biblioteca/lista_libros.html'
    context_object_name = 'libros'
    paginate_by = 12

    def get_queryset(self):
        queryset = Libro.objects.select_related('autor', 'categoria').all()
        
        # Aplicar filtros
        titulo = self.request.GET.get('titulo', '').strip()
        autor_id = self.request.GET.get('autor', '')
        categoria_id = self.request.GET.get('categoria', '')
        disponible = self.request.GET.get('disponible', '')

        if titulo:
            queryset = queryset.filter(
                Q(titulo__icontains=titulo) | Q(isbn__icontains=titulo)
            )
        
        if autor_id:
            queryset = queryset.filter(autor_id=autor_id)
        
        if categoria_id:
            queryset = queryset.filter(categoria_id=categoria_id)
        
        if disponible:
            queryset = queryset.filter(disponible=True, stock__gt=0)

        return queryset.order_by('-fecha_ingreso')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['form'] = BusquedaLibroForm(self.request.GET)
        context['total_resultados'] = self.get_queryset().count()
        return context


class DetalleLibroView(DetailView):
    """Vista para mostrar los detalles de un libro"""
    model = Libro
    template_name = 'biblioteca/detalle_libro.html'
    context_object_name = 'libro'
    slug_field = 'codigo'
    slug_url_kwarg = 'codigo'

    def get_queryset(self):
        return Libro.objects.select_related('autor', 'categoria')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        libro = self.get_object()
        context['libros_relacionados'] = Libro.objects.filter(
            categoria=libro.categoria
        ).exclude(id=libro.id).select_related('autor', 'categoria')[:4]
        
        # Mostrar si el usuario actual tiene este libro en préstamo
        if self.request.user.is_authenticated:
            context['usuario_tiene_prestamo'] = Prestamo.objects.filter(
                usuario=self.request.user,
                libro=libro,
                activo=True
            ).exists()
        
        return context


@login_required(login_url='login')
def solicitar_prestamo(request, codigo):
    """Vista para solicitar un préstamo de libro"""
    libro = get_object_or_404(Libro, codigo=codigo)

    # Verificar que el libro esté disponible
    if not libro.puede_prestarse:
        messages.error(request, f'El libro "{libro.titulo}" no está disponible.')
        return redirect('detalle_libro', codigo=codigo)

    # Verificar que el usuario no tenga un préstamo activo del mismo libro
    prestamo_existente = Prestamo.objects.filter(
        usuario=request.user,
        libro=libro,
        activo=True
    ).exists()

    if prestamo_existente:
        messages.warning(request, f'Ya tienes este libro en préstamo.')
        return redirect('detalle_libro', codigo=codigo)

    if request.method == 'POST':
        form = PrestamLibroForm(request.POST)
        if form.is_valid():
            prestamo = form.save(commit=False)
            prestamo.usuario = request.user
            prestamo.libro = libro
            prestamo.save()

            # Disminuir stock
            libro.stock -= 1
            if libro.stock == 0:
                libro.disponible = False
            libro.save()

            messages.success(
                request,
                f'Préstamo registrado exitosamente. Por favor devuelve el libro antes del {prestamo.fecha_devolucion_esperada}.'
            )
            return redirect('mis_prestamos')
    else:
        # Sugerir fecha de devolución (14 días desde hoy)
        fecha_sugerida = timezone.now().date() + timedelta(days=14)
        form = PrestamLibroForm(initial={'fecha_devolucion_esperada': fecha_sugerida})

    return render(request, 'biblioteca/solicitar_prestamo.html', {
        'libro': libro,
        'form': form
    })


@login_required(login_url='login')
def mis_prestamos(request):
    """Vista para mostrar los préstamos del usuario autenticado"""
    prestamos_activos = Prestamo.objects.filter(
        usuario=request.user,
        activo=True
    ).select_related('libro__autor', 'libro__categoria').order_by('fecha_devolucion_esperada')

    prestamos_finalizados = Prestamo.objects.filter(
        usuario=request.user,
        activo=False
    ).select_related('libro__autor', 'libro__categoria').order_by('-fecha_devolucion_real')

    return render(request, 'biblioteca/mis_prestamos.html', {
        'prestamos_activos': prestamos_activos,
        'prestamos_finalizados': prestamos_finalizados,
    })


@login_required(login_url='login')
def devolver_libro(request, prestamo_id):
    """Vista para devolver un libro"""
    prestamo = get_object_or_404(Prestamo, id=prestamo_id, usuario=request.user)

    if request.method == 'POST':
        prestamo.activo = False
        prestamo.fecha_devolucion_real = timezone.now().date()
        prestamo.save()

        # Aumentar stock del libro
        libro = prestamo.libro
        libro.stock += 1
        libro.disponible = True
        libro.save()

        messages.success(request, f'Devolución registrada exitosamente.')
        return redirect('mis_prestamos')

    return render(request, 'biblioteca/confirmar_devolucion.html', {
        'prestamo': prestamo
    })


def registro_usuario(request):
    """Vista para registrar nuevos usuarios"""
    if request.user.is_authenticated:
        return redirect('index')

    if request.method == 'POST':
        form = RegistroUsuarioForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, 'Registro exitoso. Por favor inicia sesión.')
            return redirect('login')
    else:
        form = RegistroUsuarioForm()

    return render(request, 'biblioteca/registro.html', {'form': form})


@login_required(login_url='login')
def perfil_usuario(request):
    """Vista para ver y editar el perfil del usuario"""
    if request.method == 'POST':
        form = ActualizarPerfilForm(request.POST, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Perfil actualizado exitosamente.')
            return redirect('perfil_usuario')
    else:
        form = ActualizarPerfilForm(instance=request.user)

    context = {
        'form': form,
        'prestamos_activos': Prestamo.objects.filter(
            usuario=request.user,
            activo=True
        ).count()
    }

    return render(request, 'biblioteca/perfil_usuario.html', context)


def acerca_de(request):
    """Vista de información sobre la aplicación"""
    return render(request, 'biblioteca/acerca_de.html')
