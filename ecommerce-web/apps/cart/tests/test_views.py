"""
Tests para las vistas del carrito
"""
from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth.models import User
from apps.cart.models import Cart, CartItem
from apps.products.models import Category, Product


class CartViewTest(TestCase):
    """Tests para las vistas del carrito"""

    def setUp(self):
        self.client = Client()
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

    def test_cart_detail_view_authenticated(self):
        """Test 33: Verificar vista de carrito para usuario autenticado"""
        self.client.login(username='testuser', password='testpass123')
        response = self.client.get(reverse('cart:detail'))
        self.assertEqual(response.status_code, 200)

    def test_cart_detail_view_anonymous(self):
        """Test 34: Verificar vista de carrito para usuario anónimo"""
        response = self.client.get(reverse('cart:detail'))
        self.assertEqual(response.status_code, 200)

    def test_add_to_cart_view(self):
        """Test 35: Verificar agregar producto al carrito"""
        self.client.login(username='testuser', password='testpass123')
        response = self.client.post(
            reverse('cart:add', kwargs={'product_id': self.product.id}),
            {'quantity': 2}
        )
        self.assertEqual(response.status_code, 302)  # Redirect
        cart = Cart.objects.get(user=self.user)
        self.assertEqual(cart.items.count(), 1)

    def test_update_cart_item_view(self):
        """Test 36: Verificar actualización de item en carrito"""
        self.client.login(username='testuser', password='testpass123')
        cart = Cart.objects.create(user=self.user)
        item = CartItem.objects.create(
            cart=cart,
            product=self.product,
            quantity=2
        )
        response = self.client.post(
            reverse('cart:update', kwargs={'item_id': item.id}),
            {'quantity': 5}
        )
        self.assertEqual(response.status_code, 302)
        item.refresh_from_db()
        self.assertEqual(item.quantity, 5)

    def test_remove_from_cart_view(self):
        """Test 37: Verificar eliminación de item del carrito"""
        self.client.login(username='testuser', password='testpass123')
        cart = Cart.objects.create(user=self.user)
        item = CartItem.objects.create(
            cart=cart,
            product=self.product,
            quantity=2
        )
        response = self.client.post(
            reverse('cart:remove', kwargs={'item_id': item.id})
        )
        self.assertEqual(response.status_code, 302)
        self.assertEqual(cart.items.count(), 0)

