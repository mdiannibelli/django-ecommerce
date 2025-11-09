from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from apps.orders.models import Order
from apps.orders.services import OrderService
from apps.orders.forms import CheckoutForm
from apps.cart.services import CartService
from apps.core.exceptions import CartException


@login_required
def checkout(request):
    cart_service = CartService()
    order_service = OrderService()

    try:
        cart = cart_service.get_or_create_cart(request.user)
    except CartException:
        messages.error(request, 'Could not get cart.')
        return redirect('cart:detail')

    if not cart.items.exists():
        messages.warning(request, 'Your cart is empty.')
        return redirect('cart:detail')

    if request.method == 'POST':
        form = CheckoutForm(request.POST)
        if form.is_valid():
            try:
                shipping_data = {
                    'name': form.cleaned_data['shipping_name'],
                    'address': form.cleaned_data['shipping_address'],
                    'city': form.cleaned_data['shipping_city'],
                    'state': form.cleaned_data['shipping_state'],
                    'postal_code': form.cleaned_data['shipping_postal_code'],
                    'phone': form.cleaned_data['shipping_phone'],
                }
                order = order_service.create_order_from_cart(
                    cart,
                    shipping_data,
                    form.cleaned_data['payment_method']
                )
                messages.success(request, f'Order #{order.order_number} created successfully!')
                return redirect('orders:detail', order_number=order.order_number)
            except Exception as e:
                messages.error(request, f'Error creating order: {str(e)}')
    else:
        initial_data = {}
        if hasattr(request.user, 'profile'):
            profile = request.user.profile
            initial_data = {
                'shipping_name': f"{request.user.first_name} {request.user.last_name}",
                'shipping_address': profile.address or '',
                'shipping_city': profile.city or '',
                'shipping_state': profile.state or '',
                'shipping_postal_code': profile.postal_code or '',
                'shipping_phone': profile.phone or '',
            }
        form = CheckoutForm(initial=initial_data)

    cart_total = cart_service.get_cart_total(cart)
    shipping_cost = order_service._calculate_shipping_cost(cart_total)
    total = cart_total + shipping_cost

    context = {
        'form': form,
        'cart': cart,
        'cart_total': cart_total,
        'shipping_cost': shipping_cost,
        'total': total,
    }
    return render(request, 'orders/checkout.html', context)


@login_required
def order_detail(request, order_number):
    order_service = OrderService()
    order = order_service.get_order_by_number(order_number, request.user)

    if not order:
        messages.error(request, 'Order not found.')
        return redirect('orders:list')

    context = {
        'order': order,
    }
    return render(request, 'orders/order_detail.html', context)


@login_required
def order_list(request):
    order_service = OrderService()
    orders = order_service.get_user_orders(request.user)

    context = {
        'orders': orders,
    }
    return render(request, 'orders/order_list.html', context)
