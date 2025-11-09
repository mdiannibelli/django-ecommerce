from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator
from django.db.models import Q
from apps.products.models import Product, Category
from apps.products.services import ProductService


def product_list(request):
    service = ProductService()
    products = service.get_all_products()

    category_slug = request.GET.get('category')
    if category_slug:
        products = service.filter_by_category(category_slug)

    search_query = request.GET.get('search')
    if search_query:
        products = service.search_products(search_query)

    paginator = Paginator(products, 12)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    categories = service.get_all_categories()

    context = {
        'products': page_obj,
        'categories': categories,
        'current_category': category_slug,
        'search_query': search_query,
    }
    return render(request, 'products/list.html', context)


def product_detail(request, slug):
    service = ProductService()
    product = service.get_product_by_slug(slug)

    if not product:
        from django.http import Http404
        raise Http404("Product not found")

    related_products = Product.objects.filter(
        category=product.category,
        is_active=True
    ).exclude(pk=product.pk)[:4]

    context = {
        'product': product,
        'related_products': related_products,
    }
    return render(request, 'products/detail.html', context)
