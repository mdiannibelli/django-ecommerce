class InsufficientStockException(Exception):
    """Exception when there is not enough stock of a product"""
    pass


class CartException(Exception):
    """General exception of the cart"""
    pass


class OrderException(Exception):
    """General exception of orders"""
    pass

