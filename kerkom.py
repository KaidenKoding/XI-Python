from abc import ABC, abstractmethod

class BarangElektronik(ABC):
    def __init__(self, nama, harga_dasar):
        self.nama = nama
        self.__stok = 0                
        self.__harga_dasar = harga_dasar  

    # Get/Mengambil Stok barang
    def get_stok(self):
        return self.__stok

    # Get/Mengambil harga barang
    def _get_harga_dasar(self):
        return self.__harga_dasar

    # Menambah stok
    def tambah_stok(self, jumlah):
        if jumlah < 0:
            print(f"Gagal update stok {self.nama}! Stok tidak boleh negatif ({jumlah}).")
        else:
            self.__stok += jumlah
            print(f"Berhasil menambahkan stok {self.nama}: {jumlah} unit.")

    
    @abstractmethod
    def tampilkan_detail(self):
        pass

    @abstractmethod
    def hitung_harga_total(self, jumlah):
        pass


class Laptop(BarangElektronik):
    def __init__(self, nama, harga_dasar, processor):
        super().__init__(nama, harga_dasar)
        self.processor = processor

    def tampilkan_detail(self):
        harga = self._get_harga_dasar()
        pajak = int(harga * 0.10)
        print(f"[LAPTOP] {self.nama} | Proc: {self.processor}")
        print(f"Harga Dasar: Rp {harga:,} | Pajak(10%): Rp {pajak:,}")

    def hitung_harga_total(self, jumlah):
        harga = self._get_harga_dasar()
        pajak = harga * 0.10
        return int((harga + pajak) * jumlah)


class Smartphone(BarangElektronik):
    def __init__(self, nama, harga_dasar, kamera):
        super().__init__(nama, harga_dasar)
        self.kamera = kamera

    def tampilkan_detail(self):
        harga = self._get_harga_dasar()
        pajak = int(harga * 0.05)
        print(f"[SMARTPHONE] {self.nama} | Cam: {self.kamera}")
        print(f"Harga Dasar: Rp {harga:,} | Pajak(5%): Rp {pajak:,}")

    def hitung_harga_total(self, jumlah):
        harga = self._get_harga_dasar()
        pajak = harga * 0.05
        return int((harga + pajak) * jumlah)



def proses_transaksi(daftar_barang):
    total = 0
    print("\n--- STRUK TRANSAKSI ---")
    for i, item in enumerate(daftar_barang, start=1):
        barang, jumlah = item
        print(f"{i}. ", end="")
        barang.tampilkan_detail()
        subtotal = barang.hitung_harga_total(jumlah)
        print(f"Beli: {jumlah} unit | Subtotal: Rp {subtotal:,}\n")
        total += subtotal

    print("----------------------------------------")
    print(f"TOTAL TAGIHAN: Rp {total:,}")
    print("----------------------------------------")



print("--- SETUP DATA ---")

laptop = Laptop("ROG Zephyrus", 20_000_000, "Ryzen 9")
smartphone = Smartphone("iPhone 13", 15_000_000, "12MP")

laptop.tambah_stok(10)
smartphone.tambah_stok(-5)
smartphone.tambah_stok(20)

keranjang = [
    (laptop, 2),
    (smartphone, 1)
]

proses_transaksi(keranjang)
