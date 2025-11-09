from django.db.models import Q
from apps.products.models import Product, Category
from apps.products.repositories import ProductRepository


class ProductService:

    def __init__(self):
        self.repository = ProductRepository()

    def get_all_products(self, active_only=True):
        queryset = Product.objects.all()
        if active_only:
            queryset = queryset.filter(is_active=True)
        return queryset.select_related('category')

    def get_product_by_slug(self, slug):
        try:
            return Product.objects.select_related('category').get(slug=slug, is_active=True)
        except Product.DoesNotExist:
            return None

    def search_products(self, query, active_only=True):
        queryset = Product.objects.filter(
            Q(name__icontains=query) | Q(description__icontains=query)
        )
        if active_only:
            queryset = queryset.filter(is_active=True)
        return queryset.select_related('category')

    def filter_by_category(self, category_slug, active_only=True):
        queryset = Product.objects.filter(category__slug=category_slug)
        if active_only:
            queryset = queryset.filter(is_active=True)
        return queryset.select_related('category')

    def get_all_categories(self):
        return Category.objects.all()

    def get_category_by_slug(self, slug):
        try:
            return Category.objects.get(slug=slug)
        except Category.DoesNotExist:
            return None

