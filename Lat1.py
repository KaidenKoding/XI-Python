class Bebek:
    def bunyi(self):
        return "Kwek"

class Ayam:
    def bunyi(self):
        return "Petok"

def cetak_suara(hewan):
    print(hewan.bunyi())

h1 = Bebek()
h2 = Ayam()

cetak_suara(h1)
cetak_suara(h2)