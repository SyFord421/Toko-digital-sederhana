import os
import json

class Digital_Market:
    def __init__(self):
        self.file_database = "stock_warung.json"
        self.daftar_barang = self.muat_data()

    def muat_data(self):
        if not os.path.exists(self.file_database):
            return {}
        
        try:
            with open(self.file_database, 'r') as f:
                return json.load(f)
        except (json.JSONDecodeError, ValueError):
            print("⚠️ Database rusak atau berisi log. Mereset database...")
            return {}

    def simpan_data(self):
        try:
            with open(self.file_database, 'w') as f:
                json.dump(self.daftar_barang, f, indent=4)
        except Exception as e:
            print(f"❌ Gagal menyimpan data: {e}")

    def tampilkan_menu(self):
        while True:
            print("\n" + "="*10)
            print("   DIGITAL MARKET   ")
            print("="*10)
            print("1. Tambah Barang")
            print("2. Lihat Barang dan Harga")
            print("3. Mulai Transaksi Penjualan")
            print("4. Hapus Barang")
            print("5. Keluar")

            pilih = input("\nMasukan Pilihan (1/2/3/4/5): ")

            if pilih == '1': 
                self.tambah_barang()
            elif pilih == '2':
                self.lihat_stock()
            elif pilih == '3':
                self.transaksi_penjualan()
            elif pilih == '4':
                self.hapus_barang()
            elif pilih == '5':
                print("\nToko Telah Tutup. Sampai Jumpa lagi Nanti!")
                break
            else:
                return "⚠️ Piliha Tidak Valid"

    def tambah_barang(self):
        try:
            nama = input("Masukan Nama Barang: ")
            harga = int(input("Masukan Harga Barang: "))
            stock = int(input("Masukan Jumlah Stock: "))
            
            self.daftar_barang[nama] = {
                'harga' : harga,
                'stock' : stock
            }
            self.simpan_data()
            print(f"✅ {nama} Berhasil ditambah!")
        except ValueError:
            print("❌ Error: Harga dan Stock harus berupa angka!")

    def lihat_stock(self):
        print("\n---------- Stock Dan Harga Barang ----------")
        if not self.daftar_barang:
            print("Belum Ada Barang Yang dapat di Tampilkan")
            return
        
        # Header Barang
        print("{:<15} {:<15} {:<10}".format("Nama", "Harga", "Stock"))
        print("-" * 40)
        
        for Nama, data in self.daftar_barang.items():
            print("{:<15}{:<15}{:<10}".format(Nama, data['harga'], data['stock']))

    def ubah_data(self):
        nama = input("Masukkan Nama barang yang ingin diubah: ")
        if nama in self.daftar_barang:
            data_lama = self.daftar_barang[nama]
            print(f"Data saat ini: Harga={data_lama['harga']}, Stock={data_lama['stock']}")
            harga_baru = input("Masukkan Harga Baru (kosongkan jika tetap): ")
            stock_baru = input("Masukkan Stock Baru (kosongkan jika tetap): ")
            if harga_baru:
                self.daftar_barang[nama]['harga'] = int(harga_baru)
            if stock_baru:
                self.daftar_barang[nama]['stock'] = int(stock_baru)
                self.simpan_data()
                print(f"✅ Data {nama} berhasil diperbarui!")
        else:
            print(f"❌ Barang '{nama}' tidak ditemukan.")

    def hapus_barang(self):
        print("\n--- Hapus Barang dari Database ---")
        if not self.daftar_barang:
            print("❌ Toko masih kosong, tidak ada yang bisa dihapus.")
            return

        nama = input("Masukkan Nama Barang yang ingin dihapus: ")
        
        if nama in self.daftar_barang:
            yakin = input(f"Apakah kamu yakin ingin menghapus {nama}? (y/n): ").lower()
            
            if yakin == 'y':
                del self.daftar_barang[nama]
                self.simpan_data()
                print(f"✅ {nama} telah berhasil dihapus dari database.")
            else:
                print("❌ Penghapusan dibatalkan.")
        else:
            print(f"❌ Barang '{nama}' tidak ditemukan.")

    def transaksi_penjualan(self):
        print("\n--- Menu Transaksi Penjualan ---")
        if not self.daftar_barang:
            print("❌ Belum ada barang di toko.")
            return
        nama = input("Masukkan Nama Barang yang dibeli: ")
        if nama in self.daftar_barang:
            data = self.daftar_barang[nama]
            print(f"Barang tersedia: {nama} | Harga: {data['harga']} | Stok: {data['stock']}")
            try:
                jumlah = int(input(f"Masukkan jumlah yang ingin dibeli: "))
                if jumlah <= 0:
                    print("❌ Jumlah tidak valid!")
                    return
                if jumlah <= data['stock']:
                    total_bayar = jumlah * data['harga']
                    self.daftar_barang[nama]['stock'] -= jumlah
                    self.simpan_data()
                    
                    print("\n" + "-"*45)
                    print(f"✅ Transaksi Berhasil!")
                    print(f"Barang: {nama}")
                    print(f"Jumlah: {jumlah}")
                    print(f"Total Bayar: Rp{total_bayar}")
                    print("-"*45)
                else:
                    print(f"❌ Stok tidak cukup! (Stok tersedia: {data['stock']})")
            except ValueError:
                print("❌ Input harus berupa angka!")
        else:
            print(f"❌ Barang '{nama}' tidak ditemukan.")

if __name__ == "__main__":
    Market = Digital_Market()
    Market.tampilkan_menu()
