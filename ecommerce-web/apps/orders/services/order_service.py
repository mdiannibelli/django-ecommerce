from django.core.mail import send_mail
from django.conf import settings
from apps.orders.models import Order, OrderItem
from apps.cart.models import Cart
from apps.core.exceptions import OrderException


class OrderService:

    def create_order_from_cart(self, cart, shipping_data, payment_method):
        if not cart.items.exists():
            raise OrderException("The cart is empty")

        subtotal = cart.get_total()
        shipping_cost = self._calculate_shipping_cost(subtotal)
        total = subtotal + shipping_cost

        order = Order.objects.create(
            user=cart.user if cart.user else None,
            payment_method=payment_method,
            shipping_name=shipping_data['name'],
            shipping_address=shipping_data['address'],
            shipping_city=shipping_data['city'],
            shipping_state=shipping_data['state'],
            shipping_postal_code=shipping_data['postal_code'],
            shipping_phone=shipping_data['phone'],
            subtotal=subtotal,
            shipping_cost=shipping_cost,
            total=total
        )

        for cart_item in cart.items.all():
            OrderItem.objects.create(
                order=order,
                product=cart_item.product,
                quantity=cart_item.quantity,
                price=cart_item.product.price,
                subtotal=cart_item.get_subtotal()
            )
            cart_item.product.reduce_stock(cart_item.quantity)

        cart.clear()

        self._send_order_confirmation_email(order)

        return order

    def _calculate_shipping_cost(self, subtotal):
        if subtotal >= 500:
            return 0
        return 50

    def _send_order_confirmation_email(self, order):
        try:
            subject = f'Order confirmation #{order.order_number}'
            message = f'''
            Thank you for your purchase!

            Your order #{order.order_number} has been confirmed.

            Total: ${order.total}

            We will send you an email when your order is shipped.

            Best regards,
            Ecommerce Team
            '''
            recipient = order.user.email if order.user else 'customer@example.com'
            send_mail(
                subject,
                message,
                settings.DEFAULT_FROM_EMAIL if hasattr(settings, 'DEFAULT_FROM_EMAIL') else 'noreply@ecommerce.com',
                [recipient],
                fail_silently=True,
            )
        except Exception as e:
            print(f"Error sending email: {e}")

    def get_user_orders(self, user):
        return Order.objects.filter(user=user).prefetch_related('items__product').order_by('-created_at')

    def get_order_by_number(self, order_number, user=None):
        queryset = Order.objects.filter(order_number=order_number)
        if user:
            queryset = queryset.filter(user=user)
        try:
            return queryset.prefetch_related('items__product').get()
        except Order.DoesNotExist:
            return None

