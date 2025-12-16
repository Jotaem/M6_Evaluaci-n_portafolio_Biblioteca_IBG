from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

app_name = 'biblioteca'

urlpatterns = [
    # Vistas públicas
    path('', views.IndexView.as_view(), name='index'),
    path('libros/', views.ListaLibrosView.as_view(), name='lista_libros'),
    path('libro/<str:codigo>/', views.DetalleLibroView.as_view(), name='detalle_libro'),
    path('acerca-de/', views.acerca_de, name='acerca_de'),

    # Autenticación
    path('registro/', views.registro_usuario, name='registro'),
    path('login/', auth_views.LoginView.as_view(template_name='biblioteca/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='biblioteca:index'), name='logout'),
    
    # Perfil
    path('perfil/', views.perfil_usuario, name='perfil_usuario'),

    # Préstamos
    path('prestamos/', views.mis_prestamos, name='mis_prestamos'),
    path('solicitar-prestamo/<str:codigo>/', views.solicitar_prestamo, name='solicitar_prestamo'),
    path('devolver-libro/<int:prestamo_id>/', views.devolver_libro, name='devolver_libro'),
]
