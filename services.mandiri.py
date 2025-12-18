import logging
from abc import ABC, abstractmethod
from typing import List
from models import Product, CartItem  # Wajib diimpor dari models.py

# Setup Logger
LOGGER = logging.getLogger('SERVICES')

# ---------------------------------------------------------
# 1. INTERFACE & ABSTRAKSI (Kontrak Pembayaran)
# ---------------------------------------------------------
class IPaymentProcessor(ABC):
    @abstractmethod
    def process(self, amount: float) -> bool:
        """Memproses pembayaran sejumlah amount. Return True jika sukses."""
        pass

# ---------------------------------------------------------
# 2. IMPLEMENTASI METODE PEMBAYARAN
# ---------------------------------------------------------

# --- A. Pembayaran Tunai (Original Modul) ---
class CashPayment(IPaymentProcessor):
    def process(self, amount: float) -> bool:
        LOGGER.info(f"Menerima TUNAI sejumlah: Rp{amount:,.0f}")
        return True

# --- B. Pembayaran Kartu Debit (TUGAS LATIHAN MANDIRI BAGIAN D) ---
class DebitCardPayment(IPaymentProcessor):
    def process(self, amount: float) -> bool:
        LOGGER.info("Memulai transaksi Debit...")
        print(f"\n[Sistem Bank] Memproses pembayaran sejumlah Rp{amount:,.0f}")
        
        # Simulasi Input PIN
        try:
            pin = input("Masukkan PIN Kartu Debit (6 digit): ").strip()
            
            # Validasi sederhana: harus angka dan panjangnya 6
            if len(pin) == 6 and pin.isdigit():
                LOGGER.info(f"Pembayaran Debit Berhasil. Saldo terpotong Rp{amount:,.0f}")
                return True
            else:
                LOGGER.error("PIN Salah atau Format Invalid (Harus 6 angka).")
                return False
        except Exception as e:
            LOGGER.error(f"Terjadi kesalahan sistem: {e}")
            return False

# ---------------------------------------------------------
# 3. SERVICE LOGIKA BISNIS (Shopping Cart)
# ---------------------------------------------------------
class ShoppingCart:
    """Mengelola item, kuantitas, dan total harga pesanan (SRP)."""
    
    def __init__(self):
        self._items: dict[str, CartItem] = {}

    def add_item(self, product: Product, quantity: int = 1):
        if product.id in self._items:
            self._items[product.id].quantity += quantity
        else:
            self._items[product.id] = CartItem(product=product, quantity=quantity)
        
        LOGGER.info(f"Added {quantity}x {product.name} to cart.")

    def get_items(self) -> List[CartItem]:
        return list(self._items.values())

    @property
    def total_price(self) -> float:
        return sum(item.subtotal for item in self._items.values())