import logging
from repositories import ProductRepository
from services import ShoppingCart, DebitCardPayment

# =================================================
# SETUP LOGGING
# =================================================
logging.basicConfig(
    level=logging.INFO,
    format="%(name)s - %(levelname)s - %(message)s"
)
LOGGER = logging.getLogger("MAIN_APP")


# =================================================
# ORCHESTRATOR / APPLICATION LAYER
# =================================================
class PosApp:
    def __init__(self, repository, cart, payment):
        self.repository = repository
        self.cart = cart
        self.payment = payment

    def show_products(self):
        LOGGER.info("Menampilkan produk.")
        for product in self.repository.get_all():
            print(f"[{product.id}] {product.name} Rp{product.price:,.0f}")

    def add_to_cart(self):
        product_id = input("Masukkan ID Barang: ").strip()
        product = self.repository.get_by_id(product_id)

        if not product:
            print("Produk tidak ditemukan.")
            return

        qty = int(input("Masukkan jumlah: "))
        self.cart.add_item(product, qty)
        print("Produk ditambahkan ke keranjang.")

    def checkout(self):
        if not self.cart.get_items():
            print("Keranjang kosong.")
            return

        print("\n=== RINGKASAN BELANJA ===")
        for item in self.cart.get_items():
            print(f"{item.product.name} x{item.quantity} = Rp{item.subtotal:,.0f}")

        total = self.cart.total_price
        print(f"TOTAL: Rp{total:,.0f}")

        if self.payment.process(total):
            print("Transaksi selesai. Terima kasih!")
        else:
            print("Transaksi gagal.")

    def run(self):
        while True:
            print("\nMenu:")
            print("1. Tampilkan Produk")
            print("2. Tambah ke Keranjang")
            print("3. Checkout")
            print("0. Keluar")

            choice = input("Pilih menu: ").strip()

            if choice == "1":
                self.show_products()
            elif choice == "2":
                self.add_to_cart()
            elif choice == "3":
                self.checkout()
            elif choice == "0":
                print("Keluar dari aplikasi.")
                break
            else:
                print("Menu tidak valid.")


# =================================================
# ENTRY POINT (DI DITERAPKAN DI SINI)
# =================================================
if __name__ == "__main__":
    repo = ProductRepository()
    cart = ShoppingCart()
    payment = DebitCardPayment()  # Challenge OCP/DIP

    app = PosApp(repo, cart, payment)
    app.run()
