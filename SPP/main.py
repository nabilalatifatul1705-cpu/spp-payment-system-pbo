from datetime import datetime

class Mahasiswa:
    def __init__(self, nim, nama, sisa_tagihan):
        # Enkapsulasi: Menggunakan double underscore (private attribute)
        self.__nim = nim
        self.__nama = nama
        self.__sisa_tagihan = sisa_tagihan
        self.riwayat_transaksi = []

    # Getter untuk mengakses atribut private
    def get_nim(self):
        return self.__nim

    def get_nama(self):
        return self.__nama

    def get_sisa_tagihan(self):
        return self.__sisa_tagihan

    # Method untuk memperbarui tagihan setelah validasi di controller
    def update_tagihan(self, jumlah):
        self.__sisa_tagihan -= jumlah

    def tambah_transaksi(self, transaksi):
        self.riwayat_transaksi.append(transaksi)


class TransaksiSPP:
    def __init__(self, id_transaksi, jumlah):
        self.id_transaksi = id_transaksi
        self.jumlah = jumlah
        # Menggunakan library datetime untuk mencatat waktu transaksi
        self.tanggal = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def detail(self):
        return f"[{self.tanggal}] ID: {self.id_transaksi} | Jumlah: Rp{self.jumlah:,.0f}"


class SistemKeuangan:
    """Controller untuk menangani logika bisnis pembayaran"""
    
    def proses_pembayaran(self, mhs, jumlah):
        # Validasi: Cek apakah pembayaran melebihi sisa tagihan
        if jumlah > mhs.get_sisa_tagihan():
            print(f"\n[PERINGATAN] Pembayaran Rp{jumlah:,.0f} gagal. Melebihi sisa tagihan!")
            return None
        
        if jumlah <= 0:
            print("\n[PERINGATAN] Jumlah pembayaran harus lebih dari 0!")
            return None

        # Jika valid, buat objek transaksi baru
        id_baru = f"TRX-{datetime.now().strftime('%f')}"
        transaksi = TransaksiSPP(id_baru, jumlah)
        
        # Update data di objek Mahasiswa
        mhs.update_tagihan(jumlah)
        mhs.tambah_transaksi(transaksi)
        
        print(f"\n[SUKSES] Pembayaran berhasil untuk {mhs.get_nama()}.")
        return transaksi

    def cetak_struk(self, transaksi):
        print("\n" + "="*30)
        print("      STRUK PEMBAYARAN SPP      ")
        print("="*30)
        print(transaksi.detail())
        print("="*30)


def display_menu(mhs, sistem):
    while True:
        print(f"\n--- MENU KEUANGAN (Mahasiswa: {mhs.get_nama()}) ---")
        print("1. Cek Sisa Tagihan")
        print("2. Bayar SPP")
        print("3. Lihat Riwayat Transaksi")
        print("4. Keluar")
        
        pilihan = input("Pilih menu (1-4): ")

        if pilihan == "1":
            print(f"\nSisa Tagihan {mhs.get_nama()}: Rp{mhs.get_sisa_tagihan():,.0f}")
        
        elif pilihan == "2":
            try:
                nominal = float(input("Masukkan jumlah bayar: "))
                trx = sistem.proses_pembayaran(mhs, nominal)
                if trx:
                    sistem.cetak_struk(trx)
            except ValueError:
                print("Input harus berupa angka!")

        elif pilihan == "3":
            print(f"\n--- Riwayat Transaksi {mhs.get_nama()} ---")
            if not mhs.riwayat_transaksi:
                print("Belum ada transaksi.")
            for t in mhs.riwayat_transaksi:
                print(t.detail())

        elif pilihan == "4":
            print("Terima kasih!")
            break
        else:
            print("Pilihan tidak valid.")

# --- Inisialisasi Objek ---
if __name__ == "__main__":
    # Data dummy mahasiswa
    mhs1 = Mahasiswa("2023001", "Budi Santoso", 5000000)
    bank = SistemKeuangan()
    
    # Jalankan menu
    display_menu(mhs1, bank)