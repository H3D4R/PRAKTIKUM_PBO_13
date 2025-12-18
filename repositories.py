import logging
from models import Product

LOGGER = logging.getLogger("REPOSITORY")


class ProductRepository:
    """Repository produk (simulasi database)."""

    def __init__(self):
        self._products = {
            "P001": Product("P001", "Laptop Gaming", 15_000_000),
            "P002": Product("P002", "Mouse Wireless", 250_000),
            "P003": Product("P003", "Keyboard Mech", 800_000),
        }
        LOGGER.info("ProductRepository initialized.")

    def get_all(self) -> list[Product]:
        return list(self._products.values())

    def get_by_id(self, product_id: str) -> Product | None:
        return self._products.get(product_id)
