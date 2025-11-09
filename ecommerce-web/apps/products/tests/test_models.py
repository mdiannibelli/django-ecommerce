"""
Tests para los modelos de productos
"""
from django.test import TestCase
from django.core.exceptions import ValidationError
from apps.products.models import Category, Product


class CategoryModelTest(TestCase):
    """Tests para el modelo Category"""

    def setUp(self):
        self.category = Category.objects.create(
            name='Electrónica',
            slug='electronica',
            description='Dispositivos electrónicos'
        )

    def test_category_creation(self):
        """Test 1: Verificar creación de categoría"""
        self.assertEqual(self.category.name, 'Electrónica')
        self.assertEqual(self.category.slug, 'electronica')
        self.assertTrue(self.category.created_at)

    def test_category_str(self):
        """Test 2: Verificar método __str__ de categoría"""
        self.assertEqual(str(self.category), 'Electrónica')

    def test_category_unique_slug(self):
        """Test 3: Verificar que el slug sea único"""
        with self.assertRaises(Exception):
            Category.objects.create(
                name='Otra Electrónica',
                slug='electronica'  # Mismo slug
            )

    def test_category_get_absolute_url(self):
        """Test 4: Verificar URL absoluta de categoría"""
        url = self.category.get_absolute_url()
        self.assertIn('category=electronica', url)


class ProductModelTest(TestCase):
    """Tests para el modelo Product"""

    def setUp(self):
        self.category = Category.objects.create(
            name='Electrónica',
            slug='electronica'
        )
        self.product = Product.objects.create(
            name='Smartphone',
            slug='smartphone',
            description='Un smartphone moderno',
            price=599.99,
            stock=50,
            category=self.category
        )

    def test_product_creation(self):
        """Test 5: Verificar creación de producto"""
        self.assertEqual(self.product.name, 'Smartphone')
        self.assertEqual(self.product.price, 599.99)
        self.assertEqual(self.product.stock, 50)
        self.assertTrue(self.product.is_active)

    def test_product_str(self):
        """Test 6: Verificar método __str__ de producto"""
        self.assertEqual(str(self.product), 'Smartphone')

    def test_product_is_available(self):
        """Test 7: Verificar método is_available"""
        self.assertTrue(self.product.is_available())
        
        # Producto sin stock
        self.product.stock = 0
        self.product.save()
        self.assertFalse(self.product.is_available())
        
        # Producto inactivo
        self.product.stock = 10
        self.product.is_active = False
        self.product.save()
        self.assertFalse(self.product.is_available())

    def test_product_reduce_stock(self):
        """Test 8: Verificar reducción de stock"""
        initial_stock = self.product.stock
        self.product.reduce_stock(5)
        self.assertEqual(self.product.stock, initial_stock - 5)

    def test_product_reduce_stock_insufficient(self):
        """Test 9: Verificar error al reducir stock insuficiente"""
        with self.assertRaises(ValueError):
            self.product.reduce_stock(100)  # Más que el stock disponible

    def test_product_get_absolute_url(self):
        """Test 10: Verificar URL absoluta de producto"""
        url = self.product.get_absolute_url()
        self.assertIn('smartphone', url)

