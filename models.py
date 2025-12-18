from dataclasses import dataclass

@dataclass
class Product:
    """Merepresentasikan data produk."""
    id: str
    name: str
    price: float


@dataclass
class CartItem:
    """Item dalam keranjang belanja."""
    product: Product
    quantity: int

    @property
    def subtotal(self) -> float:
        return self.product.price * self.quantity
