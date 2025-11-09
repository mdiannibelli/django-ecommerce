# Ecommerce Django

Sistema web de carrito de compras desarrollado con Django, implementando una arquitectura monolítica separada por capas.

## Características

### Funcionalidades Implementadas

1. **Gestión de Productos**

   - Listar productos disponibles con imagen, nombre, descripción y precio
   - Filtrar productos por categoría
   - Buscar productos por nombre o descripción
   - Visualizar detalle completo de cada producto

2. **Carrito de Compras**

   - Agregar productos al carrito (con cantidad seleccionable)
   - Modificar cantidad de productos en el carrito
   - Eliminar productos del carrito
   - Visualizar el carrito con subtotales por producto y total general
   - Vaciar el carrito completo
   - Persistir el carrito (sesión o base de datos)

3. **Gestión de Usuarios**

   - Registro de nuevos usuarios
   - Inicio de sesión (login/logout)
   - Perfil de usuario con datos personales
   - Historial de compras realizadas

4. **Proceso de Compra**
   - Formulario con datos de envío
   - Selección de método de pago (simulado)
   - Confirmación de orden con número de pedido
   - Email de confirmación (simulado con logs en consola)

## Arquitectura

El proyecto está organizado siguiendo una arquitectura en capas:

```
apps/
├── core/           # Utilidades compartidas y modelos base
├── products/       # Gestión de productos y categorías
├── cart/           # Carrito de compras
├── orders/         # Órdenes de compra
└── accounts/       # Gestión de usuarios
```

Cada aplicación contiene:

- `models/` - Modelos de datos
- `repositories/` - Acceso a datos (opcional)
- `services/` - Lógica de negocio
- `views/` - Vistas (controladores)
- `forms/` - Formularios
- `templates/` - Plantillas HTML
- `admin.py` - Configuración del admin de Django

## Instalación

1. **Clonar o navegar al proyecto**

   ```bash
   cd ecommerce-web
   ```

2. **Activar el entorno virtual**

   ```bash
   # Windows
   .\Scripts\activate

   # Linux/Mac
   source bin/activate
   ```

3. **Instalar dependencias**

   ```bash
   pip install -r requirements.txt
   ```

4. **Aplicar migraciones**

   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Crear superusuario (opcional)**

   ```bash
   python manage.py createsuperuser
   ```

6. **Ejecutar el servidor**

   ```bash
   python manage.py runserver
   ```

7. **Acceder a la aplicación**
   - Aplicación: http://127.0.0.1:8000/
   - Admin: http://127.0.0.1:8000/admin/

## Estructura del Proyecto

```
ecommerce-web/
├── apps/
│   ├── core/              # Utilidades compartidas
│   ├── products/          # Productos y categorías
│   ├── cart/              # Carrito de compras
│   ├── orders/            # Órdenes
│   └── accounts/          # Usuarios
├── config/                # Configuración del proyecto
├── templates/             # Templates base
├── static/                # Archivos estáticos
├── media/                 # Archivos subidos
├── manage.py
└── requirements.txt
```

## Uso

### Crear Productos y Categorías

1. Accede al panel de administración: http://127.0.0.1:8000/admin/
2. Inicia sesión con el superusuario
3. Crea categorías en "Products > Categories"
4. Crea productos en "Products > Products"

### Probar el Ecommerce

1. Navega a http://127.0.0.1:8000/products/
2. Explora los productos
3. Agrega productos al carrito
4. Regístrate o inicia sesión
5. Completa el proceso de checkout

## Tecnologías Utilizadas

- **Django 5.2.8** - Framework web
- **Bootstrap 5.3** - Framework CSS
- **SQLite** - Base de datos (desarrollo)
- **Pillow** - Manejo de imágenes

## Notas

- El sistema de email está configurado para mostrar los emails en la consola (desarrollo)
- Las imágenes se guardan en la carpeta `media/`
- El carrito persiste tanto para usuarios autenticados como para sesiones anónimas

## Autor

Desarrollado como proyecto educativo aplicando principios de análisis y diseño de sistemas.
