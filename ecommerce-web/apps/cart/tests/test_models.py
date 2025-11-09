"""
Tests para los modelos del carrito
"""
from django.test import TestCase
from django.contrib.auth.models import User
from apps.cart.models import Cart, CartItem
from apps.products.models import Category, Product


class CartModelTest(TestCase):
    """Tests para el modelo Cart"""

    def setUp(self):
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

    def test_cart_creation(self):
        """Test 20: Verificar creación de carrito"""
        cart = Cart.objects.create(user=self.user)
        self.assertEqual(cart.user, self.user)
        self.assertIsNotNone(cart.created_at)

    def test_cart_get_total(self):
        """Test 21: Verificar cálculo de total del carrito"""
        cart = Cart.objects.create(user=self.user)
        CartItem.objects.create(
            cart=cart,
            product=self.product,
            quantity=2
        )
        total = cart.get_total()
        self.assertEqual(total, 200.00)  # 2 * 100.00

    def test_cart_get_total_items(self):
        """Test 22: Verificar conteo de items en carrito"""
        cart = Cart.objects.create(user=self.user)
        CartItem.objects.create(
            cart=cart,
            product=self.product,
            quantity=3
        )
        total_items = cart.get_total_items()
        self.assertEqual(total_items, 3)

    def test_cart_clear(self):
        """Test 23: Verificar vaciado de carrito"""
        cart = Cart.objects.create(user=self.user)
        CartItem.objects.create(
            cart=cart,
            product=self.product,
            quantity=2
        )
        cart.clear()
        self.assertEqual(cart.items.count(), 0)


class CartItemModelTest(TestCase):
    """Tests para el modelo CartItem"""

    def setUp(self):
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
        self.cart = Cart.objects.create(user=self.user)

    def test_cart_item_creation(self):
        """Test 24: Verificar creación de item de carrito"""
        item = CartItem.objects.create(
            cart=self.cart,
            product=self.product,
            quantity=2
        )
        self.assertEqual(item.quantity, 2)
        self.assertEqual(item.product, self.product)

    def test_cart_item_get_subtotal(self):
        """Test 25: Verificar cálculo de subtotal de item"""
        item = CartItem.objects.create(
            cart=self.cart,
            product=self.product,
            quantity=3
        )
        subtotal = item.get_subtotal()
        self.assertEqual(subtotal, 300.00)  # 3 * 100.00

    def test_cart_item_unique_together(self):
        """Test 26: Verificar que no se puedan duplicar items"""
        CartItem.objects.create(
            cart=self.cart,
            product=self.product,
            quantity=2
        )
        # Intentar crear otro item con el mismo producto debería fallar
        with self.assertRaises(Exception):
            CartItem.objects.create(
                cart=self.cart,
                product=self.product,
                quantity=3
            )

