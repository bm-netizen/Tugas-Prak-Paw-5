"""Class Library untuk mengelola koleksi item perpustakaan."""

from library_item import LibraryItem


def format_rupiah(nominal):
    """Memformat angka menjadi teks rupiah, mis. 25000 -> "Rp25.000".

    Args:
        nominal (int): Nominal uang.

    Returns:
        str: Teks rupiah dengan pemisah ribuan titik.
    """
    return f"Rp{nominal:,}".replace(",", ".")


class Library:
    """Perpustakaan yang menyimpan dan mengelola koleksi LibraryItem."""

    def __init__(self, nama):
        """Inisialisasi perpustakaan.

        Args:
            nama (str): Nama perpustakaan.
        """
        self._nama = nama
        self.__koleksi = {}  # private: {item_id: LibraryItem}

    @property
    def nama(self):
        """str: Nama perpustakaan."""
        return self._nama

    @property
    def jumlah_koleksi(self):
        """int: Jumlah item di koleksi."""
        return len(self.__koleksi)

    def __len__(self):
        return len(self.__koleksi)

    def tambah_item(self, item):
        """Menambahkan item ke koleksi.

        Args:
            item (LibraryItem): Item yang ditambahkan.

        Returns:
            bool: True jika berhasil.

        Raises:
            TypeError: Jika item bukan turunan LibraryItem.
            ValueError: Jika ID item sudah terdaftar.
        """
        if not isinstance(item, LibraryItem):
            raise TypeError("Item harus turunan LibraryItem")
        if item.item_id in self.__koleksi:
            raise ValueError(f"ID {item.item_id} sudah terdaftar")
        self.__koleksi[item.item_id] = item
        return True

    def hapus_item(self, item_id):
        """Menghapus item dari koleksi.

        Args:
            item_id (str): ID item.

        Returns:
            LibraryItem | None: Item yang dihapus, atau None jika tidak ada.
        """
        return self.__koleksi.pop(item_id, None)

    def cari_berdasarkan_id(self, item_id):
        """Mencari item berdasarkan ID (tidak peka huruf besar/kecil).

        Args:
            item_id (str): ID item.

        Returns:
            LibraryItem | None: Item yang ditemukan atau None.
        """
        return self.__koleksi.get(item_id.strip().upper())

    def cari_berdasarkan_judul(self, kata_kunci):
        """Mencari item yang judulnya mengandung kata kunci.

        Args:
            kata_kunci (str): Kata kunci (tidak peka huruf besar/kecil).

        Returns:
            list[LibraryItem]: Daftar item yang cocok.
        """
        kunci = kata_kunci.strip().lower()
        return [item for item in self.__koleksi.values()
                if kunci in item.judul.lower()]

    def item_tersedia(self):
        """Mengambil item yang sedang tidak dipinjam.

        Returns:
            list[LibraryItem]: Item yang tersedia.
        """
        return [item for item in self.__koleksi.values()
                if not item.is_dipinjam]

    def semua_item(self):
        """Mengambil seluruh item (salinan list, koleksi asli tetap aman).

        Returns:
            list[LibraryItem]: Semua item.
        """
        return list(self.__koleksi.values())

    def pinjam_item(self, item_id):
        """Meminjam item berdasarkan ID.

        Args:
            item_id (str): ID item.

        Returns:
            str: Pesan hasil peminjaman.
        """
        item = self.cari_berdasarkan_id(item_id)
        if item is None:
            return f"Item {item_id} tidak ditemukan."
        if item.pinjam():
            return (f"'{item.judul}' berhasil dipinjam "
                    f"(maks. {item.lama_pinjam()} hari).")
        return f"'{item.judul}' sedang dipinjam orang lain."

    def kembalikan_item(self, item_id, hari_terlambat=0):
        """Mengembalikan item dan menghitung denda.

        Args:
            item_id (str): ID item.
            hari_terlambat (int): Jumlah hari terlambat.

        Returns:
            str: Pesan hasil pengembalian beserta denda.
        """
        item = self.cari_berdasarkan_id(item_id)
        if item is None:
            return f"Item {item_id} tidak ditemukan."
        if not item.kembalikan():
            return f"'{item.judul}' tidak sedang dipinjam."
        denda = item.hitung_denda(hari_terlambat)  # polymorphism
        return (f"'{item.judul}' dikembalikan. Terlambat {hari_terlambat} "
                f"hari, denda {format_rupiah(denda)}")

    def tampilkan_katalog(self, hanya_tersedia=False):
        """Mencetak katalog item.

        Args:
            hanya_tersedia (bool): Jika True, hanya tampilkan item tersedia.

        Returns:
            None
        """
        daftar = self.item_tersedia() if hanya_tersedia else self.semua_item()
        judul = "ITEM TERSEDIA" if hanya_tersedia else "KATALOG LENGKAP"
        print(f"\n{judul} - {self.nama} ({len(daftar)} item)")
        print("-" * 70)
        if not daftar:
            print("(kosong)")
        for item in daftar:
            print(item)
        print("-" * 70)
