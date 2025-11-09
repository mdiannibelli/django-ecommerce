"""
Tests para las vistas de órdenes
"""
from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth.models import User
from apps.orders.models import Order
from apps.cart.models import Cart, CartItem
from apps.products.models import Category, Product


class OrderViewTest(TestCase):
    """Tests para las vistas de órdenes"""

    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123',
            email='test@example.com'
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
        CartItem.objects.create(
            cart=self.cart,
            product=self.product,
            quantity=2
        )

    def test_checkout_view_requires_login(self):
        """Test 46: Verificar que checkout requiere autenticación"""
        response = self.client.get(reverse('orders:checkout'))
        self.assertEqual(response.status_code, 302)  # Redirect to login

    def test_checkout_view_authenticated(self):
        """Test 47: Verificar vista de checkout para usuario autenticado"""
        self.client.login(username='testuser', password='testpass123')
        response = self.client.get(reverse('orders:checkout'))
        self.assertEqual(response.status_code, 200)

    def test_order_list_view(self):
        """Test 48: Verificar lista de órdenes"""
        self.client.login(username='testuser', password='testpass123')
        response = self.client.get(reverse('orders:list'))
        self.assertEqual(response.status_code, 200)

    def test_order_detail_view(self):
        """Test 49: Verificar detalle de orden"""
        self.client.login(username='testuser', password='testpass123')
        order = Order.objects.create(
            user=self.user,
            payment_method='credit_card',
            shipping_name='Juan Pérez',
            shipping_address='Calle 123',
            shipping_city='Ciudad',
            shipping_state='Estado',
            shipping_postal_code='12345',
            shipping_phone='1234567890',
            subtotal=100.00,
            total=100.00
        )
        response = self.client.get(
            reverse('orders:detail', kwargs={'order_number': order.order_number})
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, order.order_number)

