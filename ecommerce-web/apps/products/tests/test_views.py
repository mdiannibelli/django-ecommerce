"""
Tests para las vistas de productos
"""
from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth.models import User
from apps.products.models import Category, Product


class ProductListViewTest(TestCase):
    """Tests para la vista de lista de productos"""

    def setUp(self):
        self.client = Client()
        self.category = Category.objects.create(
            name='Electrónica',
            slug='electronica'
        )
        self.product1 = Product.objects.create(
            name='Producto 1',
            slug='producto-1',
            description='Descripción 1',
            price=100.00,
            stock=10,
            category=self.category
        )
        self.product2 = Product.objects.create(
            name='Producto 2',
            slug='producto-2',
            description='Descripción 2',
            price=200.00,
            stock=20,
            category=self.category
        )

    def test_product_list_view(self):
        """Test 11: Verificar que la vista de lista funciona"""
        response = self.client.get(reverse('products:list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Producto 1')
        self.assertContains(response, 'Producto 2')

    def test_product_list_filter_by_category(self):
        """Test 12: Verificar filtro por categoría"""
        response = self.client.get(
            reverse('products:list') + '?category=electronica'
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Producto 1')

    def test_product_list_search(self):
        """Test 13: Verificar búsqueda de productos"""
        response = self.client.get(
            reverse('products:list') + '?search=Producto 1'
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Producto 1')
        self.assertNotContains(response, 'Producto 2')


class ProductDetailViewTest(TestCase):
    """Tests para la vista de detalle de producto"""

    def setUp(self):
        self.client = Client()
        self.category = Category.objects.create(
            name='Electrónica',
            slug='electronica'
        )
        self.product = Product.objects.create(
            name='Smartphone',
            slug='smartphone',
            description='Un smartphone',
            price=599.99,
            stock=50,
            category=self.category
        )

    def test_product_detail_view(self):
        """Test 14: Verificar vista de detalle de producto"""
        response = self.client.get(
            reverse('products:detail', kwargs={'slug': 'smartphone'})
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Smartphone')
        self.assertContains(response, '599.99')

    def test_product_detail_not_found(self):
        """Test 15: Verificar 404 para producto inexistente"""
        response = self.client.get(
            reverse('products:detail', kwargs={'slug': 'no-existe'})
        )
        self.assertEqual(response.status_code, 404)

