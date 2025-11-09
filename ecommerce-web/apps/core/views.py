from django.shortcuts import render


def home(request):
    from apps.products.models import Product
    featured_products = Product.objects.filter(is_active=True)[:8]

    context = {
        'featured_products': featured_products,
    }
    return render(request, 'core/home.html', context)
