
from apps.cart.models import Cart, CartItem


class CartRepository:
    def get_by_user(self, user):
        try:
            return Cart.objects.prefetch_related('items__product').get(user=user)
        except Cart.DoesNotExist:
            return None

    def get_by_session_key(self, session_key):
        try:
            return Cart.objects.prefetch_related('items__product').get(session_key=session_key, user=None)
        except Cart.DoesNotExist:
            return None

