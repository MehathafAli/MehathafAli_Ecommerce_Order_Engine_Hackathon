from store.models import Product

def lock_product(product_id):
    """Acquires a row-level lock on the Product row using select_for_update."""
    try:
        return Product.objects.select_for_update().get(id=product_id)
    except Product.DoesNotExist:
        return None
