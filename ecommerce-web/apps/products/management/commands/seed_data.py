"""
Management command para poblar la base de datos con datos de ejemplo
Uso: python manage.py seed_data
"""
from django.core.management.base import BaseCommand
from django.utils.text import slugify
from apps.products.models import Category, Product


class Command(BaseCommand):
    help = 'Pobla la base de datos con categorías y productos de ejemplo'

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS('Iniciando seed de datos...'))

        # Crear categorías
        categories_data = [
            {
                'name': 'Electrónica',
                'description': 'Dispositivos electrónicos y gadgets',
            },
            {
                'name': 'Ropa',
                'description': 'Ropa y accesorios de moda',
            },
            {
                'name': 'Hogar',
                'description': 'Artículos para el hogar y decoración',
            },
            {
                'name': 'Deportes',
                'description': 'Equipamiento deportivo y fitness',
            },
            {
                'name': 'Libros',
                'description': 'Libros y material de lectura',
            },
        ]

        categories = {}
        for cat_data in categories_data:
            slug = slugify(cat_data['name'])
            category, created = Category.objects.get_or_create(
                slug=slug,
                defaults={
                    'name': cat_data['name'],
                    'description': cat_data['description'],
                }
            )
            categories[cat_data['name']] = category
            if created:
                self.stdout.write(self.style.SUCCESS(f'[OK] Categoria creada: {category.name}'))
            else:
                self.stdout.write(self.style.WARNING(f'[EXISTS] Categoria ya existe: {category.name}'))

        # Crear productos
        products_data = [
            # Electrónica
            {
                'name': 'Smartphone Samsung Galaxy',
                'description': 'Smartphone de última generación con pantalla AMOLED de 6.5 pulgadas, 128GB de almacenamiento y cámara de 64MP.',
                'price': 899.99,
                'stock': 50,
                'category': 'Electrónica',
            },
            {
                'name': 'Laptop HP Pavilion',
                'description': 'Laptop con procesador Intel Core i7, 16GB RAM, 512GB SSD y pantalla Full HD de 15.6 pulgadas.',
                'price': 1299.99,
                'stock': 30,
                'category': 'Electrónica',
            },
            {
                'name': 'Auriculares Bluetooth Sony',
                'description': 'Auriculares inalámbricos con cancelación de ruido activa y batería de hasta 30 horas.',
                'price': 249.99,
                'stock': 75,
                'category': 'Electrónica',
            },
            {
                'name': 'Tablet iPad Air',
                'description': 'Tablet con pantalla Retina de 10.9 pulgadas, chip A14 Bionic y 256GB de almacenamiento.',
                'price': 749.99,
                'stock': 40,
                'category': 'Electrónica',
            },
            {
                'name': 'Smartwatch Apple Watch',
                'description': 'Reloj inteligente con GPS, monitor de frecuencia cardíaca y resistencia al agua.',
                'price': 399.99,
                'stock': 60,
                'category': 'Electrónica',
            },
            # Ropa
            {
                'name': 'Camiseta Básica Algodón',
                'description': 'Camiseta 100% algodón, cómoda y versátil. Disponible en varios colores.',
                'price': 19.99,
                'stock': 100,
                'category': 'Ropa',
            },
            {
                'name': 'Jeans Clásicos',
                'description': 'Jeans de corte clásico, tela denim de alta calidad. Disponible en varios talles.',
                'price': 79.99,
                'stock': 80,
                'category': 'Ropa',
            },
            {
                'name': 'Zapatillas Deportivas',
                'description': 'Zapatillas cómodas para uso diario y deporte. Suela antideslizante.',
                'price': 89.99,
                'stock': 90,
                'category': 'Ropa',
            },
            {
                'name': 'Chaqueta Impermeable',
                'description': 'Chaqueta resistente al agua, ideal para días lluviosos. Con capucha.',
                'price': 129.99,
                'stock': 45,
                'category': 'Ropa',
            },
            # Hogar
            {
                'name': 'Set de Sábanas Algodón',
                'description': 'Set completo de sábanas 100% algodón egipcio. Incluye sábana bajera, encimera y 2 fundas de almohada.',
                'price': 59.99,
                'stock': 70,
                'category': 'Hogar',
            },
            {
                'name': 'Lámpara de Mesa LED',
                'description': 'Lámpara moderna con luz LED regulable. Base de metal y pantalla de tela.',
                'price': 39.99,
                'stock': 55,
                'category': 'Hogar',
            },
            {
                'name': 'Juego de Ollas Acero Inoxidable',
                'description': 'Set de 5 ollas de acero inoxidable con tapa. Incluye sartén y cacerola.',
                'price': 149.99,
                'stock': 35,
                'category': 'Hogar',
            },
            {
                'name': 'Alfombra Moderna',
                'description': 'Alfombra de diseño moderno, fácil de limpiar. Tamaño 200x300 cm.',
                'price': 199.99,
                'stock': 25,
                'category': 'Hogar',
            },
            # Deportes
            {
                'name': 'Pelota de Fútbol',
                'description': 'Pelota oficial de fútbol, tamaño 5. Material sintético de alta calidad.',
                'price': 29.99,
                'stock': 120,
                'category': 'Deportes',
            },
            {
                'name': 'Mancuernas Ajustables',
                'description': 'Par de mancuernas ajustables de 2.5kg a 20kg cada una. Ideal para entrenamiento en casa.',
                'price': 89.99,
                'stock': 40,
                'category': 'Deportes',
            },
            {
                'name': 'Bicicleta de Montaña',
                'description': 'Bicicleta todo terreno con 21 velocidades, frenos de disco y suspensión delantera.',
                'price': 599.99,
                'stock': 15,
                'category': 'Deportes',
            },
            {
                'name': 'Yoga Mat Premium',
                'description': 'Colchoneta de yoga antideslizante, extra gruesa para mayor comodidad.',
                'price': 34.99,
                'stock': 65,
                'category': 'Deportes',
            },
            # Libros
            {
                'name': 'El Código Da Vinci',
                'description': 'Novela de misterio y suspenso del autor Dan Brown. Edición de bolsillo.',
                'price': 14.99,
                'stock': 200,
                'category': 'Libros',
            },
            {
                'name': 'Python para Principiantes',
                'description': 'Guía completa para aprender programación en Python desde cero.',
                'price': 29.99,
                'stock': 150,
                'category': 'Libros',
            },
            {
                'name': 'Cien Años de Soledad',
                'description': 'Obra maestra de Gabriel García Márquez. Edición especial con prólogo del autor.',
                'price': 19.99,
                'stock': 180,
                'category': 'Libros',
            },
            {
                'name': 'El Arte de la Guerra',
                'description': 'Tratado militar clásico de Sun Tzu. Edición comentada y anotada.',
                'price': 12.99,
                'stock': 220,
                'category': 'Libros',
            },
        ]

        created_count = 0
        updated_count = 0

        for prod_data in products_data:
            category = categories[prod_data['category']]
            slug = slugify(prod_data['name'])
            
            product, created = Product.objects.get_or_create(
                slug=slug,
                defaults={
                    'name': prod_data['name'],
                    'description': prod_data['description'],
                    'price': prod_data['price'],
                    'stock': prod_data['stock'],
                    'category': category,
                    'is_active': True,
                }
            )
            
            if created:
                created_count += 1
                self.stdout.write(self.style.SUCCESS(f'[OK] Producto creado: {product.name}'))
            else:
                # Actualizar datos si el producto ya existe
                product.name = prod_data['name']
                product.description = prod_data['description']
                product.price = prod_data['price']
                product.stock = prod_data['stock']
                product.category = category
                product.is_active = True
                product.save()
                updated_count += 1
                self.stdout.write(self.style.WARNING(f'[UPDATED] Producto actualizado: {product.name}'))

        self.stdout.write(self.style.SUCCESS(
            f'\n[COMPLETADO] Seed de datos finalizado!\n'
            f'  - Categorias: {len(categories)}\n'
            f'  - Productos creados: {created_count}\n'
            f'  - Productos actualizados: {updated_count}\n'
            f'  - Total productos: {Product.objects.count()}'
        ))

