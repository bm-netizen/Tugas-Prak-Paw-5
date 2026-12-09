"""Program utama untuk menguji Sistem Manajemen Perpustakaan."""

from library import Library, format_rupiah
from library_item import Book, LibraryItem, Magazine


def judul(teks):
    """Mencetak judul bagian.

    Args:
        teks (str): Teks judul.
    """
    print("\n" + "=" * 70)
    print(f" {teks}")
    print("=" * 70)


def main():
    """Menjalankan skenario pengujian seluruh fitur."""
    perpus = Library("Perpustakaan ITERA")

    # 1. Menambah item
    judul("1. MENAMBAH ITEM")
    koleksi = [
        Book("B001", "Laskar Pelangi", 2005, "Andrea Hirata",
             "978-979-3062-79-1", 529),
        Book("B002", "Clean Code", 2008, "Robert C. Martin",
             "978-0-13-235088-4", 464),
        Book("B003", "Python Crash Course", 2019, "Eric Matthes",
             "978-1-59327-928-8", 544),
        Magazine("M001", "National Geographic Indonesia", 2026,
                 "Oktober 2026", "Kompas Gramedia"),
        Magazine("M002", "Majalah Tempo", 2026, "No. 4821", "Tempo Media"),
    ]
    for item in koleksi:
        perpus.tambah_item(item)
        print(f"+ Ditambahkan: {item.get_detail()}")
    print(f"\nJumlah koleksi: {perpus.jumlah_koleksi} item "
          f"(objek dibuat: {LibraryItem.jumlah_item()})")

    # Validasi: ID duplikat ditolak
    try:
        perpus.tambah_item(Book("B001", "Duplikat", 2020, "X", "-", 1))
    except ValueError as err:
        print(f"! Gagal menambah: {err}")

    # 2. Menampilkan katalog
    judul("2. KATALOG")
    perpus.tampilkan_katalog()

    # 3. Mencari item
    judul("3. PENCARIAN")
    print("Cari judul 'code':")
    for item in perpus.cari_berdasarkan_judul("code"):
        print(f"  {item}")
    print("Cari judul 'majalah':")
    for item in perpus.cari_berdasarkan_judul("majalah"):
        print(f"  {item}")
    print("Cari ID 'm001':")
    hasil = perpus.cari_berdasarkan_id("m001")
    print(f"  {hasil.get_detail() if hasil else 'Tidak ditemukan'}")
    print("Cari ID 'X999':")
    hasil = perpus.cari_berdasarkan_id("X999")
    print(f"  {hasil.get_detail() if hasil else 'Tidak ditemukan'}")

    # 4. Status ketersediaan (peminjaman)
    judul("4. PEMINJAMAN & STATUS KETERSEDIAAN")
    print(perpus.pinjam_item("B002"))
    print(perpus.pinjam_item("M001"))
    print(perpus.pinjam_item("B002"))  # sudah dipinjam
    perpus.tampilkan_katalog(hanya_tersedia=True)

    # 5. Polymorphism: method sama, perilaku berbeda
    judul("5. POLYMORPHISM - DENDA KETERLAMBATAN 25 HARI")
    for item in perpus.semua_item():
        print(f"{item.jenis:<7} {item.judul:<32} "
              f"maks {item.lama_pinjam():>2} hari, "
              f"denda {format_rupiah(item.hitung_denda(25)):>9}")

    print()
    print(perpus.kembalikan_item("B002", hari_terlambat=3))
    print(perpus.kembalikan_item("M001", hari_terlambat=30))
    print(perpus.kembalikan_item("B003"))  # tidak sedang dipinjam

    # 6. Encapsulation
    judul("6. ENCAPSULATION")
    buku = perpus.cari_berdasarkan_id("B001")
    print(f"ISBN lewat property : {buku.isbn}")
    try:
        buku.is_dipinjam = True
    except AttributeError:
        print("is_dipinjam tidak bisa diubah langsung (read-only property)")
    try:
        buku.judul = "   "
    except ValueError as err:
        print(f"Setter judul menolak nilai kosong: {err}")
    print(f"Akses __koleksi langsung -> ada? "
          f"{hasattr(perpus, '__koleksi')}")

    # 7. Abstract class tidak bisa diinstansiasi
    judul("7. ABSTRACT CLASS")
    try:
        LibraryItem("X1", "Item Abstrak", 2026)
    except TypeError as err:
        print(f"LibraryItem tidak bisa dibuat langsung: {err}")

    perpus.tampilkan_katalog()


if __name__ == "__main__":
    main()
