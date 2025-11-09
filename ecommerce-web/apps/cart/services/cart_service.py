from django.contrib.auth.models import AnonymousUser
from apps.cart.models import Cart, CartItem
from apps.products.models import Product
from apps.core.exceptions import CartException, InsufficientStockException


class CartService:

    def get_or_create_cart(self, user, session_key=None):
        if user and not isinstance(user, AnonymousUser):
            cart, created = Cart.objects.get_or_create(user=user)
        else:
            if not session_key:
                raise CartException("User or session_key is required")
            cart, created = Cart.objects.get_or_create(session_key=session_key, user=None)
        return cart

    def add_product(self, cart, product_id, quantity=1):
        try:
            product = Product.objects.get(pk=product_id)
        except Product.DoesNotExist:
            raise CartException("The product does not exist")

        if not product.is_available():
            raise CartException("The product is not available")

        if product.stock < quantity:
            raise InsufficientStockException(
                f"Insufficient stock. Available: {product.stock}, Requested: {quantity}"
            )

        cart_item, created = CartItem.objects.get_or_create(
            cart=cart,
            product=product,
            defaults={'quantity': quantity}
        )

        if not created:
            new_quantity = cart_item.quantity + quantity
            if new_quantity > product.stock:
                raise InsufficientStockException(
                    f"Insufficient stock. Available: {product.stock}, Requested: {new_quantity}"
                )
            cart_item.quantity = new_quantity
            cart_item.save()

        return cart_item

    def update_quantity(self, cart_item_id, quantity):
        try:
            cart_item = CartItem.objects.select_related('product', 'cart').get(pk=cart_item_id)
        except CartItem.DoesNotExist:
            raise CartException("The cart item does not exist")

        if quantity <= 0:
            cart_item.delete()
            return None

        if quantity > cart_item.product.stock:
            raise InsufficientStockException(
                f"Insufficient stock. Available: {cart_item.product.stock}, Requested: {quantity}"
            )

        cart_item.quantity = quantity
        cart_item.save()
        return cart_item

    def remove_item(self, cart_item_id):
        try:
            cart_item = CartItem.objects.get(pk=cart_item_id)
            cart_item.delete()
            return True
        except CartItem.DoesNotExist:
            raise CartException("The cart item does not exist")

    def clear_cart(self, cart):
        cart.clear()
        return True

    def get_cart_total(self, cart):
        return cart.get_total()

    def get_cart_items(self, cart):
        return cart.items.select_related('product').all()

