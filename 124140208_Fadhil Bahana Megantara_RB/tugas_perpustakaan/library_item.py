"""Model item perpustakaan: abstract class LibraryItem, Book, dan Magazine."""

from abc import ABC, abstractmethod


class LibraryItem(ABC):
    """Abstract base class untuk semua item perpustakaan.

    Atribut penting dibuat protected (_) atau private (__) dan
    diakses melalui property (encapsulation).
    """

    _jumlah_item = 0  # atribut class: jumlah item yang pernah dibuat

    def __init__(self, item_id, judul, tahun_terbit):
        """Inisialisasi item.

        Args:
            item_id (str): ID unik item, mis. "B001".
            judul (str): Judul item.
            tahun_terbit (int): Tahun terbit.
        """
        if not judul or not judul.strip():
            raise ValueError("Judul tidak boleh kosong")
        self._item_id = item_id          # protected
        self._judul = judul.strip()      # protected
        self._tahun_terbit = tahun_terbit
        self.__is_dipinjam = False       # private (name mangling)
        LibraryItem._jumlah_item += 1

    # ---------- Property (getter/setter) ----------

    @property
    def item_id(self):
        """str: ID item (read-only)."""
        return self._item_id

    @property
    def judul(self):
        """str: Judul item."""
        return self._judul

    @judul.setter
    def judul(self, nilai):
        if not nilai or not nilai.strip():
            raise ValueError("Judul tidak boleh kosong")
        self._judul = nilai.strip()

    @property
    def tahun_terbit(self):
        """int: Tahun terbit (read-only)."""
        return self._tahun_terbit

    @property
    def is_dipinjam(self):
        """bool: True jika item sedang dipinjam (read-only dari luar)."""
        return self.__is_dipinjam

    @property
    def status(self):
        """str: Status ketersediaan dalam bentuk teks."""
        return "Dipinjam" if self.__is_dipinjam else "Tersedia"

    @classmethod
    def jumlah_item(cls):
        """Mengembalikan jumlah objek item yang pernah dibuat.

        Returns:
            int: Jumlah item.
        """
        return LibraryItem._jumlah_item

    # ---------- Perilaku umum ----------

    def pinjam(self):
        """Meminjam item jika tersedia.

        Returns:
            bool: True jika berhasil dipinjam, False jika sedang dipinjam.
        """
        if self.__is_dipinjam:
            return False
        self.__is_dipinjam = True
        return True

    def kembalikan(self):
        """Mengembalikan item yang sedang dipinjam.

        Returns:
            bool: True jika berhasil dikembalikan, False jika memang
            tidak sedang dipinjam.
        """
        if not self.__is_dipinjam:
            return False
        self.__is_dipinjam = False
        return True

    # ---------- Abstract method (wajib di-override subclass) ----------

    @property
    @abstractmethod
    def jenis(self):
        """str: Nama jenis item, mis. "Buku"."""

    @abstractmethod
    def get_detail(self):
        """Mengembalikan detail khusus item.

        Returns:
            str: Deskripsi detail item.
        """

    @abstractmethod
    def hitung_denda(self, hari_terlambat):
        """Menghitung denda keterlambatan.

        Args:
            hari_terlambat (int): Jumlah hari terlambat.

        Returns:
            int: Besar denda dalam rupiah.
        """

    @abstractmethod
    def lama_pinjam(self):
        """Batas lama peminjaman.

        Returns:
            int: Lama peminjaman maksimal dalam hari.
        """

    def __str__(self):
        return (f"[{self.item_id}] {self.jenis:<7} | {self.judul:<35} | "
                f"{self.status}")


class Book(LibraryItem):
    """Item perpustakaan berupa buku."""

    DENDA_PER_HARI = 1000

    def __init__(self, item_id, judul, tahun_terbit, penulis, isbn,
                 jumlah_halaman):
        """Inisialisasi buku.

        Args:
            item_id (str): ID unik.
            judul (str): Judul buku.
            tahun_terbit (int): Tahun terbit.
            penulis (str): Nama penulis.
            isbn (str): Nomor ISBN.
            jumlah_halaman (int): Jumlah halaman.
        """
        super().__init__(item_id, judul, tahun_terbit)
        self._penulis = penulis
        self.__isbn = isbn  # private
        self._jumlah_halaman = jumlah_halaman

    @property
    def penulis(self):
        """str: Nama penulis."""
        return self._penulis

    @property
    def isbn(self):
        """str: Nomor ISBN (read-only)."""
        return self.__isbn

    @property
    def jenis(self):
        return "Buku"

    def get_detail(self):
        return (f"Buku '{self.judul}' karya {self.penulis} "
                f"({self.tahun_terbit}), {self._jumlah_halaman} halaman, "
                f"ISBN {self.isbn}")

    def hitung_denda(self, hari_terlambat):
        return max(0, hari_terlambat) * self.DENDA_PER_HARI

    def lama_pinjam(self):
        return 14


class Magazine(LibraryItem):
    """Item perpustakaan berupa majalah."""

    DENDA_PER_HARI = 500
    DENDA_MAKSIMAL = 10000

    def __init__(self, item_id, judul, tahun_terbit, edisi, penerbit):
        """Inisialisasi majalah.

        Args:
            item_id (str): ID unik.
            judul (str): Judul majalah.
            tahun_terbit (int): Tahun terbit.
            edisi (str): Edisi/nomor majalah.
            penerbit (str): Nama penerbit.
        """
        super().__init__(item_id, judul, tahun_terbit)
        self._edisi = edisi
        self._penerbit = penerbit

    @property
    def edisi(self):
        """str: Edisi majalah."""
        return self._edisi

    @property
    def jenis(self):
        return "Majalah"

    def get_detail(self):
        return (f"Majalah '{self.judul}' edisi {self.edisi} "
                f"terbitan {self._penerbit} ({self.tahun_terbit})")

    def hitung_denda(self, hari_terlambat):
        # Denda majalah lebih murah dan dibatasi maksimal
        denda = max(0, hari_terlambat) * self.DENDA_PER_HARI
        return min(denda, self.DENDA_MAKSIMAL)

    def lama_pinjam(self):
        return 7
