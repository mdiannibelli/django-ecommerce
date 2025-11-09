from apps.products.models import Product, Category


class ProductRepository:

    def get_by_id(self, product_id):
        try:
            return Product.objects.get(pk=product_id)
        except Product.DoesNotExist:
            return None

    def get_by_slug(self, slug):
        try:
            return Product.objects.get(slug=slug)
        except Product.DoesNotExist:
            return None

    def get_available_products(self):
        return Product.objects.filter(is_active=True, stock__gt=0)

