from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from apps.cart.models import Cart, CartItem
from apps.cart.services import CartService
from apps.cart.forms import AddToCartForm, UpdateCartItemForm
from apps.core.exceptions import CartException, InsufficientStockException


def cart_detail(request):
    service = CartService()

    if request.user.is_authenticated:
        cart = service.get_or_create_cart(request.user)
    else:
        if not request.session.session_key:
            request.session.create()
        cart = service.get_or_create_cart(None, request.session.session_key)

    cart_items = service.get_cart_items(cart)
    cart_total = service.get_cart_total(cart)

    context = {
        'cart': cart,
        'cart_items': cart_items,
        'cart_total': cart_total,
    }
    return render(request, 'cart/cart_detail.html', context)


@require_POST
def add_to_cart(request, product_id):
    service = CartService()
    form = AddToCartForm(request.POST)

    if form.is_valid():
        quantity = form.cleaned_data['quantity']

        try:
            if request.user.is_authenticated:
                cart = service.get_or_create_cart(request.user)
            else:
                if not request.session.session_key:
                    request.session.create()
                cart = service.get_or_create_cart(None, request.session.session_key)

            service.add_product(cart, product_id, quantity)
            messages.success(request, 'Product added to cart successfully.')
        except InsufficientStockException as e:
            messages.error(request, str(e))
        except CartException as e:
            messages.error(request, str(e))
        except Exception as e:
            messages.error(request, 'Error adding product to cart.')

    return redirect('products:list')


@require_POST
def update_cart_item(request, item_id):
    service = CartService()
    form = UpdateCartItemForm(request.POST)

    if form.is_valid():
        quantity = form.cleaned_data['quantity']

        try:
            service.update_quantity(item_id, quantity)
            if quantity == 0:
                messages.success(request, 'Product removed from cart.')
            else:
                messages.success(request, 'Quantity updated successfully.')
        except InsufficientStockException as e:
            messages.error(request, str(e))
        except CartException as e:
            messages.error(request, str(e))

    return redirect('cart:detail')


@require_POST
def remove_from_cart(request, item_id):
    service = CartService()

    try:
        service.remove_item(item_id)
        messages.success(request, 'Product removed from cart.')
    except CartException as e:
        messages.error(request, str(e))

    return redirect('cart:detail')


@require_POST
def clear_cart(request):
    service = CartService()

    if request.user.is_authenticated:
        cart = service.get_or_create_cart(request.user)
    else:
        if not request.session.session_key:
            request.session.create()
        cart = service.get_or_create_cart(None, request.session.session_key)

    service.clear_cart(cart)
    messages.success(request, 'Cart cleared successfully.')

    return redirect('cart:detail')
