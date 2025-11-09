"""
Tests para los modelos de órdenes
"""
from django.test import TestCase
from django.contrib.auth.models import User
from apps.orders.models import Order, OrderItem
from apps.products.models import Category, Product


class OrderModelTest(TestCase):
    """Tests para el modelo Order"""

    def setUp(self):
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

    def test_order_creation(self):
        """Test 38: Verificar creación de orden"""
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
            shipping_cost=50.00,
            total=150.00
        )
        self.assertIsNotNone(order.order_number)
        self.assertEqual(order.user, self.user)
        self.assertEqual(order.total, 150.00)

    def test_order_generate_order_number(self):
        """Test 39: Verificar generación de número de orden único"""
        order1 = Order.objects.create(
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
        order2 = Order.objects.create(
            user=self.user,
            payment_method='credit_card',
            shipping_name='Juan Pérez',
            shipping_address='Calle 123',
            shipping_city='Ciudad',
            shipping_state='Estado',
            shipping_postal_code='12345',
            shipping_phone='1234567890',
            subtotal=200.00,
            total=200.00
        )
        self.assertNotEqual(order1.order_number, order2.order_number)


class OrderItemModelTest(TestCase):
    """Tests para el modelo OrderItem"""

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
        self.order = Order.objects.create(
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

    def test_order_item_creation(self):
        """Test 40: Verificar creación de item de orden"""
        item = OrderItem.objects.create(
            order=self.order,
            product=self.product,
            quantity=2,
            price=100.00,
            subtotal=200.00
        )
        self.assertEqual(item.quantity, 2)
        self.assertEqual(item.subtotal, 200.00)

    def test_order_item_subtotal_calculation(self):
        """Test 41: Verificar cálculo automático de subtotal"""
        item = OrderItem(
            order=self.order,
            product=self.product,
            quantity=3,
            price=100.00
        )
        item.save()
        self.assertEqual(item.subtotal, 300.00)  # 3 * 100.00

