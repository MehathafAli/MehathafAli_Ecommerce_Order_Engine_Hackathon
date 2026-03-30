from store.core.lock_manager import lock_product

class OutOfStockError(Exception):
    pass

def reserve_stock(product_id, quantity):
    """Reserves stock for a given product with row locking to prevent negative stock."""
    product = lock_product(product_id)
    if product is None:
        raise ValueError(f"Product {product_id} not found")
        
    if product.stock < quantity:
        raise OutOfStockError(f"Not enough stock for {product.name}. Requested: {quantity}, Available: {product.stock}")
        
    product.stock -= quantity
    product.save()
    return product

def release_stock(product_id, quantity):
    """Releases stock by adding items back to the product stock level."""
    product = lock_product(product_id)
    if product:
        product.stock += quantity
        product.save()
