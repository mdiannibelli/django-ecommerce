from apps.cart.models import Cart


def cart(request):
    cart_obj = None
    cart_total = 0
    cart_items_count = 0

    if request.user.is_authenticated:
        try:
            cart_obj = Cart.objects.prefetch_related('items__product').get(user=request.user)
            cart_total = cart_obj.get_total()
            cart_items_count = cart_obj.get_total_items()
        except Cart.DoesNotExist:
            pass
    else:
        session_key = request.session.session_key
        if session_key:
            try:
                cart_obj = Cart.objects.prefetch_related('items__product').get(
                    session_key=session_key,
                    user=None
                )
                cart_total = cart_obj.get_total()
                cart_items_count = cart_obj.get_total_items()
            except Cart.DoesNotExist:
                pass

    return {
        'cart': cart_obj,
        'cart_total': cart_total,
        'cart_items_count': cart_items_count,
    }

