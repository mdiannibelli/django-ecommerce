"""
Tests para los servicios de órdenes
"""
from django.test import TestCase
from django.contrib.auth.models import User
from apps.orders.models import Order, OrderItem
from apps.orders.services import OrderService
from apps.cart.models import Cart, CartItem
from apps.products.models import Category, Product
from apps.core.exceptions import OrderException


class OrderServiceTest(TestCase):
    """Tests para OrderService"""

    def setUp(self):
        self.service = OrderService()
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

    def test_create_order_from_cart(self):
        """Test 42: Verificar creación de orden desde carrito"""
        shipping_data = {
            'name': 'Juan Pérez',
            'address': 'Calle 123',
            'city': 'Ciudad',
            'state': 'Estado',
            'postal_code': '12345',
            'phone': '1234567890'
        }
        order = self.service.create_order_from_cart(
            self.cart,
            shipping_data,
            'credit_card'
        )
        self.assertIsNotNone(order)
        self.assertEqual(order.user, self.user)
        self.assertEqual(order.items.count(), 1)

    def test_create_order_empty_cart(self):
        """Test 43: Verificar error al crear orden con carrito vacío"""
        # Usar el carrito existente pero vaciarlo
        self.cart.items.all().delete()
        shipping_data = {
            'name': 'Juan Pérez',
            'address': 'Calle 123',
            'city': 'Ciudad',
            'state': 'Estado',
            'postal_code': '12345',
            'phone': '1234567890'
        }
        with self.assertRaises(OrderException):
            self.service.create_order_from_cart(
                self.cart,
                shipping_data,
                'credit_card'
            )

    def test_calculate_shipping_cost(self):
        """Test 44: Verificar cálculo de costo de envío"""
        # Envío gratis para compras >= 500
        cost1 = self.service._calculate_shipping_cost(500)
        self.assertEqual(cost1, 0)
        
        # Envío estándar para compras < 500
        cost2 = self.service._calculate_shipping_cost(100)
        self.assertEqual(cost2, 50)

    def test_get_user_orders(self):
        """Test 45: Verificar obtención de órdenes de usuario"""
        shipping_data = {
            'name': 'Juan Pérez',
            'address': 'Calle 123',
            'city': 'Ciudad',
            'state': 'Estado',
            'postal_code': '12345',
            'phone': '1234567890'
        }
        order = self.service.create_order_from_cart(
            self.cart,
            shipping_data,
            'credit_card'
        )
        orders = self.service.get_user_orders(self.user)
        self.assertEqual(orders.count(), 1)
        self.assertEqual(orders.first(), order)

