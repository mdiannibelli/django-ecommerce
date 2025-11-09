"""
Tests para los servicios de productos
"""
from django.test import TestCase
from apps.products.models import Category, Product
from apps.products.services import ProductService


class ProductServiceTest(TestCase):
    """Tests para ProductService"""

    def setUp(self):
        self.service = ProductService()
        self.category = Category.objects.create(
            name='Electrónica',
            slug='electronica'
        )
        self.product1 = Product.objects.create(
            name='Producto Activo',
            slug='producto-activo',
            description='Descripción',
            price=100.00,
            stock=10,
            category=self.category,
            is_active=True
        )
        self.product2 = Product.objects.create(
            name='Producto Inactivo',
            slug='producto-inactivo',
            description='Descripción',
            price=200.00,
            stock=20,
            category=self.category,
            is_active=False
        )

    def test_get_all_products(self):
        """Test 16: Verificar obtención de todos los productos"""
        products = self.service.get_all_products()
        self.assertEqual(products.count(), 1)  # Solo activos
        
        products_all = self.service.get_all_products(active_only=False)
        self.assertEqual(products_all.count(), 2)

    def test_get_product_by_slug(self):
        """Test 17: Verificar obtención de producto por slug"""
        product = self.service.get_product_by_slug('producto-activo')
        self.assertIsNotNone(product)
        self.assertEqual(product.name, 'Producto Activo')
        
        product_inactive = self.service.get_product_by_slug('producto-inactivo')
        self.assertIsNone(product_inactive)  # No devuelve inactivos

    def test_search_products(self):
        """Test 18: Verificar búsqueda de productos"""
        results = self.service.search_products('Activo')
        self.assertEqual(results.count(), 1)
        self.assertEqual(results.first().name, 'Producto Activo')

    def test_filter_by_category(self):
        """Test 19: Verificar filtro por categoría"""
        results = self.service.filter_by_category('electronica')
        self.assertEqual(results.count(), 1)
        self.assertEqual(results.first().category, self.category)

