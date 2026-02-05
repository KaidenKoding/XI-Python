class BarangElektronik :
    def __init__(barang, name, stok, harga_dasar):
        barang.name = name          
        barang.stok = stok              
        barang.harga_dasar = harga_dasar
        
    def tampilkan_detail(barang):
        print(f"Nama Barang: {barang.name} | Stok: {barang.stok} | Harga: {barang.harga}")
    
    def hitung_harga_total(barang):
        