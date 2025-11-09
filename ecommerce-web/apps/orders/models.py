from django.db import models
from django.conf import settings
from django.core.validators import MinValueValidator
from apps.products.models import Product
from apps.core.models import TimeStampedModel


class Order(TimeStampedModel):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('processing', 'Processing'),
        ('shipped', 'Shipped'),
        ('delivered', 'Delivered'),
        ('cancelled', 'Cancelled'),
    ]

    PAYMENT_METHOD_CHOICES = [
        ('credit_card', 'Credit card'),
        ('debit_card', 'Debit card'),
        ('paypal', 'PayPal'),
        ('cash', 'Cash'),
    ]

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='orders',
        verbose_name='User'
    )
    order_number = models.CharField(max_length=20, unique=True, verbose_name='Order number')
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='pending',
        verbose_name='Status'
    )
    payment_method = models.CharField(
        max_length=20,
        choices=PAYMENT_METHOD_CHOICES,
        verbose_name='Payment method'
    )
    # Datos de envío
    shipping_name = models.CharField(max_length=100, verbose_name='Full name')
    shipping_address = models.TextField(verbose_name='Shipping address')
    shipping_city = models.CharField(max_length=100, verbose_name='City')
    shipping_state = models.CharField(max_length=100, verbose_name='State/Province')
    shipping_postal_code = models.CharField(max_length=20, verbose_name='Postal code')
    shipping_phone = models.CharField(max_length=20, verbose_name='Phone')
    # Totales
    subtotal = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(0)],
        verbose_name='Subtotal'
    )
    shipping_cost = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0,
        validators=[MinValueValidator(0)],
        verbose_name='Shipping cost'
    )
    total = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(0)],
        verbose_name='Total amount'
    )

    class Meta:
        verbose_name = 'Order'
        verbose_name_plural = 'Orders'
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['order_number']),
            models.Index(fields=['user', '-created_at']),
        ]

    def __str__(self):
        return f'Order {self.order_number} - {self.user.username}'

    def generate_order_number(self):
        import random
        import string
        while True:
            order_number = ''.join(random.choices(string.ascii_uppercase + string.digits, k=10))
            if not Order.objects.filter(order_number=order_number).exists():
                return order_number

    def save(self, *args, **kwargs):
        if not self.order_number:
            self.order_number = self.generate_order_number()
        super().save(*args, **kwargs)


class OrderItem(TimeStampedModel):
    order = models.ForeignKey(
        Order,
        on_delete=models.CASCADE,
        related_name='items',
        verbose_name='Order'
    )
    product = models.ForeignKey(
        Product,
        on_delete=models.PROTECT,
        related_name='order_items',
        verbose_name='Product'
    )
    quantity = models.PositiveIntegerField(verbose_name='Quantity')
    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(0)],
        verbose_name='Unit price'
    )
    subtotal = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(0)],
        verbose_name='Subtotal amount'
    )

    class Meta:
        verbose_name = 'Order item'
        verbose_name_plural = 'Order items'
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.quantity} x {self.product.name} - Order {self.order.order_number}'

    def save(self, *args, **kwargs):
        self.subtotal = self.price * self.quantity
        super().save(*args, **kwargs)
