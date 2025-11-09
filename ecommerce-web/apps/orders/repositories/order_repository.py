from apps.orders.models import Order


class OrderRepository:

    def get_by_id(self, order_id):
        try:
            return Order.objects.prefetch_related('items__product').get(pk=order_id)
        except Order.DoesNotExist:
            return None

    def get_by_order_number(self, order_number):
        try:
            return Order.objects.prefetch_related('items__product').get(order_number=order_number)
        except Order.DoesNotExist:
            return None

