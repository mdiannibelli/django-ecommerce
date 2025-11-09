from django.db import models
from django.conf import settings
from apps.products.models import Product
from apps.core.models import TimeStampedModel


class Cart(TimeStampedModel):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name='cart',
        verbose_name='User'
    )
    session_key = models.CharField(max_length=40, null=True, blank=True, verbose_name='Session key')

    class Meta:
        verbose_name = 'Cart'
        verbose_name_plural = 'Carts'
        ordering = ['-created_at']

    def __str__(self):
        if self.user:
            return f'Cart of {self.user.username}'
        return f'Session cart {self.session_key}'

    def get_total(self):
        return sum(item.get_subtotal() for item in self.items.all())

    def get_total_items(self):
        return sum(item.quantity for item in self.items.all())

    def clear(self):
        self.items.all().delete()


class CartItem(TimeStampedModel):
    cart = models.ForeignKey(
        Cart,
        on_delete=models.CASCADE,
        related_name='items',
        verbose_name='Cart'
    )
    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name='cart_items',
        verbose_name='Product'
    )
    quantity = models.PositiveIntegerField(default=1, verbose_name='Quantity')

    class Meta:
        verbose_name = 'Cart item'
        verbose_name_plural = 'Cart items'
        unique_together = ['cart', 'product']
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.quantity} x {self.product.name}'

    def get_subtotal(self):
        return self.product.price * self.quantity
