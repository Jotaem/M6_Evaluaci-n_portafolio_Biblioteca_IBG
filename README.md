# Biblioteca IBG - Sistema de Gestión de Biblioteca

## 📚 Descripción

**Biblioteca IBG** es una aplicación web moderna desarrollada con Django para la gestión integral de una biblioteca especializada en temáticas bíblicas, teológicas y de crecimiento cristiano. La aplicación permite a los usuarios buscar, ver detalles de libros y solicitar préstamos, mientras que los administradores pueden gestionar el catálogo completo.

## 🎯 Características Principales

### Para Usuarios Regulares
- 📖 **Catálogo Completo**: Acceso a más de 600 títulos disponibles
- 🔍 **Búsqueda Avanzada**: Filtra libros por título, autor y categoría
- 📋 **Gestión de Préstamos**: 
  - Solicita préstamos de libros
  - Controla tus préstamos activos
  - Registra devoluciones
  - Recibe alertas de libros atrasados
- 👤 **Perfil de Usuario**: Gestiona tu información personal y ve tus préstamos
- 🔐 **Autenticación Segura**: Registro y login con validación

### Para Administradores
- 🔧 **Panel de Administración**: Gestión completa de todos los datos
- 📚 **Gestión de Libros**: CRUD de libros con validaciones
- ✍️ **Gestión de Autores**: Crear y organizar autores
- 🏷️ **Gestión de Categorías**: Clasificar libros por tipo
- 📊 **Gestión de Préstamos**: Controlar todos los préstamos del sistema
- 👥 **Gestión de Permisos**: Control de acceso por rol

## 🛠️ Tecnologías Implementadas

### Backend
- **Framework**: Django 6.0
- **Lenguaje**: Python 3.11+
- **Base de Datos**: SQLite (desarrollo) / PostgreSQL (producción)
- **ORM**: Django ORM

### Frontend
- **Bootstrap**: 5.3 (interfaz responsiva)
- **Bootstrap Icons**: Iconos modernos
- **HTML5** / **CSS3**
- **JavaScript**: Interactividad con Bootstrap

### Competencias Técnicas Implementadas

#### 1. **Características Fundamentales de Django**
- Arquitectura MVT (Model-View-Template)
- Configuración de proyecto y aplicaciones
- Rutas y URLs con expresiones regulares
- Middleware de seguridad

#### 2. **Modelos de Base de Datos**
```python
- Autor: Gestión de autores
- Categoria: Clasificación de libros
- Libro: Información completa con relaciones
- Prestamo: Control de préstamos y devoluciones
```

Características:
- Relaciones ForeignKey y ManyToMany
- Validadores personalizados
- Métodos de modelo (@property)
- Índices de base de datos para optimización

#### 3. **Formularios Django**
- Formularios personalizados con validación
- Validación de datos de usuario
- Integración con Bootstrap para estilos
- Validación de email única
- Formularios heredados de UserCreationForm

#### 4. **Autenticación y Autorización**
- Sistema de autenticación integrado de Django
- Registro de nuevos usuarios con validación
- Login seguro con sesiones
- Logout con redirección
- Decoradores @login_required para proteger vistas
- Control de acceso basado en permisos
- Identificación de administradores vs usuarios regulares

#### 5. **Vistas y Templates**
- Vistas basadas en clases (CBV): ListView, DetailView
- Vistas basadas en funciones (FBV) para lógica personalizada
- Context processors para datos globales
- Paginación de resultados
- Búsqueda y filtrado dinámico
- Templates heredados con bloques (base.html)

#### 6. **Panel de Administración Personalizado**
- Configuración avanzada de ModelAdmin
- Listados personalizados con campos relevantes
- Búsqueda y filtrado en admin
- Campos readonly para auditoría
- Fieldsets para organizar campos
- Métodos personalizados para mostrar información

#### 7. **Gestión de Datos**
- Comando personalizado de Django para cargar CSV
- Crear/actualizar desde archivo externo
- Manejo de errores y logging
- Validación de datos al importar

## 📋 Requisitos

### Requisitos de Sistema
- Python 3.11 o superior
- pip (gestor de paquetes de Python)
- Git (para control de versiones)

### Dependencias del Proyecto
```
Django==6.0
```

## 🚀 Instalación y Configuración

### 1. Clonar el Repositorio
```bash
git clone https://github.com/Jotaem/M6_Evaluacion_portafolio_Biblioteca_IBG.git
cd M6_Evaluacion_portafolio_Biblioteca_IBG
```

### 2. Crear Entorno Virtual
```bash
# En Windows
python -m venv venv
.\venv\Scripts\activate

# En Linux/Mac
python -m venv venv
source venv/bin/activate
```

### 3. Instalar Dependencias
```bash
pip install django
```

### 4. Aplicar Migraciones
```bash
python manage.py migrate
```

### 5. Crear Superusuario
```bash
python manage.py createsuperuser
```

Luego establece la contraseña:
```bash
# Usuario: admin
# Email: admin@biblioteca.local
# Contraseña: Admin123456 (para desarrollo)
```

### 6. Cargar Datos desde CSV
```bash
python manage.py cargar_libros
```

Este comando cargará automáticamente los 413 libros del archivo `Biblioteca IBG - Biblioteca.csv`

### 7. Ejecutar el Servidor
```bash
python manage.py runserver
```

La aplicación estará disponible en: `http://localhost:8000`

## 📖 Guía de Uso

### Para Usuarios Regulares

#### Crear Cuenta
1. Haz clic en "Registrarse" en la barra de navegación
2. Completa el formulario con:
   - Usuario
   - Correo electrónico
   - Nombre y apellido (opcional)
   - Contraseña (mínimo 8 caracteres)
3. Haz clic en "Registrarse"

#### Buscar Libros
1. Ve a "Catálogo" en el menú principal
2. Utiliza los filtros:
   - **Título**: Búsqueda por nombre del libro
   - **Autor**: Selecciona un autor de la lista
   - **Categoría**: Filtra por tipo de libro
   - **Disponibles**: Marca para ver solo libros con stock
3. Haz clic en "Buscar"

#### Solicitar Préstamo
1. Ve al "Catálogo" y busca un libro
2. Haz clic en "Ver Detalles"
3. Si el libro está disponible, haz clic en "Solicitar Préstamo"
4. Selecciona la fecha de devolución (máximo 30 días)
5. Confirma el préstamo

#### Ver Mis Préstamos
1. Inicia sesión
2. Haz clic en "Mis Préstamos" en el menú
3. Verás:
   - Préstamos activos con fechas de devolución
   - Alertas si hay retrasos
   - Botón para devolver libros
   - Historial de préstamos finalizados

#### Editar Perfil
1. Haz clic en tu usuario (esquina superior derecha)
2. Selecciona "Mi Perfil"
3. Edita:
   - Correo electrónico
   - Nombre
   - Apellido
4. Haz clic en "Guardar Cambios"

### Para Administradores

#### Acceder al Panel
1. Inicia sesión como administrador
2. Haz clic en "Administración" en el menú (solo visible si eres admin)
3. O ve directamente a: `http://localhost:8000/admin/`

#### Gestionar Libros
1. En el panel, selecciona "Libros"
2. Puedes:
   - **Ver**: Lista con búsqueda y filtros por categoría, disponibilidad, fecha
   - **Crear**: Haz clic en "Agregar Libro"
   - **Editar**: Haz clic en un libro existente
   - **Eliminar**: Selecciona y elige "Eliminar"

#### Gestionar Autores
1. Selecciona "Autores"
2. Operaciones CRUD completas con búsqueda

#### Gestionar Categorías
1. Selecciona "Categorías"
2. Administra los tipos de libros

#### Gestionar Préstamos
1. Selecciona "Préstamos"
2. Visualiza todos los préstamos del sistema
3. Marca devoluciones si es necesario
4. Identifica préstamos atrasados

## 📁 Estructura del Proyecto

```
M6_Evaluacion_Portafolio/
├── biblioteca_config/
│   ├── settings.py          # Configuración del proyecto
│   ├── urls.py              # URLs principales
│   └── wsgi.py              # Configuración WSGI
├── biblioteca/
│   ├── migrations/          # Migraciones de BD
│   ├── management/commands/ # Comandos personalizados
│   ├── templates/           # Templates HTML
│   │   └── biblioteca/
│   │       ├── base.html
│   │       ├── index.html
│   │       ├── lista_libros.html
│   │       ├── detalle_libro.html
│   │       ├── login.html
│   │       ├── registro.html
│   │       ├── mis_prestamos.html
│   │       ├── solicitar_prestamo.html
│   │       ├── perfil_usuario.html
│   │       ├── acerca_de.html
│   │       └── confirmar_devolucion.html
│   ├── static/              # Archivos estáticos
│   ├── admin.py             # Configuración del admin
│   ├── forms.py             # Formularios personalizados
│   ├── models.py            # Modelos de la BD
│   ├── urls.py              # URLs de la app
│   └── views.py             # Vistas
├── Biblioteca IBG - Biblioteca.csv  # Datos de libros
├── manage.py                # Script de gestión de Django
├── set_admin_password.py    # Script para establecer contraseña
└── requirements.txt         # Dependencias del proyecto
```

## 🔐 Credenciales de Desarrollo

### Administrador
- **Usuario**: admin
- **Email**: admin@biblioteca.local
- **Contraseña**: Admin123456

⚠️ **NOTA**: Cambiar estas credenciales antes de pasar a producción.

## 📊 Base de Datos

### Modelos Principales

#### **Autor**
- id (PrimaryKey)
- nombre (String, único)
- biografia (Text, opcional)
- fecha_creacion (DateTime)
- fecha_actualizacion (DateTime)

#### **Categoria**
- id (PrimaryKey)
- nombre (String, único)
- descripcion (Text, opcional)
- fecha_creacion (DateTime)

#### **Libro**
- id (PrimaryKey)
- titulo (String)
- autor (ForeignKey → Autor)
- codigo (String, único)
- isbn (String, opcional)
- categoria (ForeignKey → Categoria)
- stock (Integer)
- disponible (Boolean)
- descripcion (Text, opcional)
- fecha_ingreso (DateTime)
- fecha_actualizacion (DateTime)

#### **Prestamo**
- id (PrimaryKey)
- usuario (ForeignKey → User)
- libro (ForeignKey → Libro)
- fecha_prestamo (DateTime)
- fecha_devolucion_esperada (Date)
- fecha_devolucion_real (Date, opcional)
- activo (Boolean)

## 🎨 Diseño y Interfaz

- **Paleta de Colores**:
  - Primario: #2c5282 (Azul profundo)
  - Secundario: #f39c12 (Naranja dorado)
  - Neutral: Escala de grises

- **Componentes**:
  - Barra de navegación sticky con collapse responsivo
  - Tarjetas con efectos hover
  - Tablas responsivas
  - Formularios validados con feedback visual
  - Alertas contextuales (éxito, error, advertencia, info)
  - Paginación de resultados
  - Breadcrumbs de navegación

## 🐛 Solución de Problemas

### El servidor no inicia
```bash
# Verifica que el entorno virtual esté activado
# En Windows: .\venv\Scripts\activate
# En Linux/Mac: source venv/bin/activate

# Reinstala Django
pip install --upgrade django
```

### Erro: "No module named 'django'"
```bash
# Instala las dependencias
pip install django
```

### La base de datos no se carga
```bash
# Aplica las migraciones nuevamente
python manage.py migrate --run-syncdb

# Intenta cargar los datos
python manage.py cargar_libros
```

### Cambiar credenciales del admin
```bash
python manage.py changepassword admin
```

## 📚 Recursos Adicionales

- [Documentación de Django](https://docs.djangoproject.com/)
- [Bootstrap 5 Documentation](https://getbootstrap.com/docs/5.0/)
- [Python Official Documentation](https://docs.python.org/3/)

## 📝 Commits Realizados

El proyecto mantiene un historial de cambios descriptivos mediante commits en Git:

1. **Inicio**: Configuración inicial del proyecto Django
2. **Modelos**: Creación de modelos Autor, Categoria, Libro, Prestamo
3. **Admin**: Configuración y personalización del panel de administración
4. **Formularios**: Implementación de formularios personalizados
5. **Vistas**: Desarrollo de vistas para CRUD y lógica de negocio
6. **Templates**: Creación de templates con Bootstrap
7. **Autenticación**: Sistema de login, logout y registro
8. **CSV**: Importación de datos desde archivo CSV
9. **README**: Documentación completa del proyecto

## 🎓 Propósito Educativo

Este proyecto fue desarrollado como parte de la **Evaluación del Portafolio del Módulo 6** del programa de **Talento Digital**, demostrando el dominio en:

- ✅ Características fundamentales de Django
- ✅ Herramientas administrativas de Django
- ✅ Templates con contenido dinámico
- ✅ Formularios y validación
- ✅ Autenticación y autorización
- ✅ Módulo de administración personalizado
- ✅ Interfaz con Bootstrap
- ✅ Control de versiones con Git

## 📄 Licencia

Este proyecto es de uso educativo. Para más información contacta con el desarrollador.

## 👨‍💻 Autor

Desarrollado como proyecto de evaluación - Módulo 6 Django  
**2025 - Biblioteca IBG**

---

**¡Gracias por usar Biblioteca IBG!** 📚
