import logging
from repositories import ProductRepository
# PENTING: Import DebitCardPayment yang baru dibuat
from services.mandiri import IPaymentProcessor, ShoppingCart, CashPayment, DebitCardPayment
from models import Product

LOGGER = logging.getLogger('MAIN_APP')

# ... (Class PosApp TIDAK BOLEH DIUBAH SAMA SEKALI) ...
class PosApp:
    # ... (isi kode PosApp sama persis seperti sebelumnya) ...
    def __init__(self, repository: ProductRepository, payment_processor: IPaymentProcessor):
        self.repository = repository
        self.payment_processor = payment_processor
        self.cart = ShoppingCart()
    
    # ... (method lain di PosApp tetap sama) ...
    def _display_menu(self):
        # ... kode asli ...
        pass # placeholder untuk kode asli yang tidak diubah
        
    def _handle_add_item(self):
        # ... kode asli ...
        pass 
        
    def _handle_checkout(self):
         # ... kode asli ...
         # Perhatikan: PosApp tetap memanggil .process(), 
         # tidak peduli apakah itu Cash atau Debit.
        total = self.cart.total_price
        if total == 0:
            LOGGER.warning("Keranjang kosong.")
            return
            
        LOGGER.info(f"\nTotal Belanja: Rp {total:,.0f}")
        
        # PosApp tidak tahu kita pakai Debit, dia hanya tahu 'payment_processor'
        success = self.payment_processor.process(total)
        
        if success:
            LOGGER.info("TRANSAKSI BERHASIL.")
            self._print_receipt()
            self.cart = ShoppingCart()
        else:
            LOGGER.error("TRANSAKSI GAGAL.")

    def _print_receipt(self):
        # ... kode asli ...
        pass


# --- TITIK MASUK UTAMA (MODIFIKASI DI SINI) ---
if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format='%(name)s - %(levelname)s - %(message)s')

    # 1. Instantiate Lapisan Data
    repo = ProductRepository()

    # 2. Instantiate Service (GANTI DARI CASH KE DEBIT DI SINI)
    # payment_method = CashPayment()  <-- Kode Lama (Dikomunikasikan)
    
    # Implementasi Latihan Bagian D:
    print(">>> MODE SISTEM: PEMBAYARAN VIA KARTU DEBIT <<<")
    payment_method = DebitCardPayment() 

    # 3. Inject Dependencies (PosApp menerima 'sparepart' baru tanpa protes)
    app = PosApp(repository=repo, payment_processor=payment_method)

    # Loop CLI (Tetap sama)
    while True:
        print("\nMenu:")
        print("1. Tampilkan Produk")
        print("2. Tambah ke Keranjang")
        print("3. Checkout")
        print("4. Keluar")
        
        choice = input("Pilih opsi (1-4): ")

        if choice == "1":
            app._display_menu() # Panggil method asli (sebelumnya ada typo _display_menu di prompt user, pastikan pakai _display_menu)
        elif choice == "2":
            app._handle_add_item()
        elif choice == "3":
            app._handle_checkout()
        elif choice == "4":
            LOGGER.info("Aplikasi dihentikan.")
            break
        else:
            LOGGER.warning("Pilihan tidak valid.")