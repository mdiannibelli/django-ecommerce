"""
Tests para los servicios del carrito
"""
from django.test import TestCase
from django.contrib.auth.models import User
from apps.cart.models import Cart, CartItem
from apps.cart.services import CartService
from apps.products.models import Category, Product
from apps.core.exceptions import CartException, InsufficientStockException


class CartServiceTest(TestCase):
    """Tests para CartService"""

    def setUp(self):
        self.service = CartService()
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        self.category = Category.objects.create(
            name='Electrónica',
            slug='electronica'
        )
        self.product = Product.objects.create(
            name='Producto Test',
            slug='producto-test',
            description='Descripción',
            price=100.00,
            stock=50,
            category=self.category
        )

    def test_get_or_create_cart_authenticated(self):
        """Test 27: Verificar obtención/creación de carrito para usuario autenticado"""
        cart = self.service.get_or_create_cart(self.user)
        self.assertIsNotNone(cart)
        self.assertEqual(cart.user, self.user)

    def test_add_product_to_cart(self):
        """Test 28: Verificar agregar producto al carrito"""
        cart = self.service.get_or_create_cart(self.user)
        item = self.service.add_product(cart, self.product.id, quantity=2)
        self.assertEqual(item.quantity, 2)
        self.assertEqual(item.product, self.product)

    def test_add_product_insufficient_stock(self):
        """Test 29: Verificar error al agregar producto con stock insuficiente"""
        cart = self.service.get_or_create_cart(self.user)
        with self.assertRaises(InsufficientStockException):
            self.service.add_product(cart, self.product.id, quantity=100)

    def test_update_cart_item_quantity(self):
        """Test 30: Verificar actualización de cantidad en carrito"""
        cart = self.service.get_or_create_cart(self.user)
        item = self.service.add_product(cart, self.product.id, quantity=2)
        updated_item = self.service.update_quantity(item.id, 5)
        self.assertEqual(updated_item.quantity, 5)

    def test_remove_item_from_cart(self):
        """Test 31: Verificar eliminación de item del carrito"""
        cart = self.service.get_or_create_cart(self.user)
        item = self.service.add_product(cart, self.product.id, quantity=2)
        result = self.service.remove_item(item.id)
        self.assertTrue(result)
        self.assertEqual(cart.items.count(), 0)

    def test_clear_cart(self):
        """Test 32: Verificar vaciado completo del carrito"""
        cart = self.service.get_or_create_cart(self.user)
        self.service.add_product(cart, self.product.id, quantity=2)
        self.service.clear_cart(cart)
        self.assertEqual(cart.items.count(), 0)

