class Item:
    """Class induk untuk semua koleksi perpustakaan."""

    def __init__(self, judul, tahun):
        self.__judul = judul      # tanda __ artinya private (Encapsulation)
        self.__tahun = tahun

    @property
    def judul(self):              # getter: cara resmi membaca data private
        return self.__judul

    @property
    def tahun(self):
        return self.__tahun

    def deskripsi(self):
        return f"{self.__judul} ({self.__tahun})"


class Buku(Item):                 # Buku mewarisi Item (Inheritance)
    def __init__(self, judul, tahun, penulis):
        super().__init__(judul, tahun)
        self.penulis = penulis

    def deskripsi(self):          # menimpa method induk (Polymorphism)
        return f"Buku: {self.judul} oleh {self.penulis} ({self.tahun})"


class Majalah(Item):
    def __init__(self, judul, tahun, edisi):
        super().__init__(judul, tahun)
        self.edisi = edisi

    def deskripsi(self):
        return f"Majalah: {self.judul} edisi {self.edisi} ({self.tahun})"


def hitung_per_tahun(daftar_item):
    """Menghitung jumlah koleksi per tahun terbit."""
    hasil = {}                            # dictionary kosong
    for item in daftar_item:              # perulangan for
        if item.tahun in hasil:           # percabangan if-else
            hasil[item.tahun] += 1        # operator aritmatika
        else:
            hasil[item.tahun] = 1
    return hasil
