# Tugas Pertemuan 5 — Sistem Manajemen Perpustakaan Sederhana (Python OOP)

**Nama:** Fadhil Bahana Megantara
**NIM:** 124140208
**Kelas:** RB

## Struktur Folder

```
124140208_Fadhil Bahana Megantara_RB/
├── latihan/                  # file latihan 01–06 dari modul (isi sendiri)
├── tugas_perpustakaan/
│   ├── library_item.py       # LibraryItem (abstract), Book, Magazine
│   ├── library.py            # Library (pengelola koleksi)
│   └── main.py               # skrip pengujian
├── README.md
└── .gitignore
```

## Deskripsi Program

Program ini adalah sistem perpustakaan berbasis OOP yang bisa:

- menambah item (buku dan majalah), dengan validasi ID duplikat dan judul kosong
- menampilkan katalog lengkap atau hanya item yang tersedia
- mencari item berdasarkan judul (sebagian kata, tidak peka huruf besar/kecil) atau ID
- meminjam dan mengembalikan item, termasuk status ketersediaan dan denda keterlambatan

### Penerapan 4 Pilar OOP

| Pilar | Penerapan |
|---|---|
| **Abstraction** | `LibraryItem(ABC)` adalah abstract class dengan abstract method `get_detail()`, `hitung_denda()`, `lama_pinjam()`, dan abstract property `jenis`. Class ini tidak bisa diinstansiasi langsung (dibuktikan di bagian 7 output). |
| **Inheritance** | `Book` dan `Magazine` mewarisi `LibraryItem`, memanggil `super().__init__()`, dan memakai ulang method `pinjam()`, `kembalikan()`, serta `__str__()` dari parent. |
| **Encapsulation** | Atribut protected (`_item_id`, `_judul`, `_penulis`, ...) dan private (`__is_dipinjam`, `__isbn`, `Library.__koleksi`). Akses lewat `@property`: `is_dipinjam`, `isbn`, `item_id`, `status` bersifat read-only, sedangkan `judul` punya setter dengan validasi. Status pinjam hanya bisa diubah lewat `pinjam()`/`kembalikan()`. |
| **Polymorphism** | Method yang sama memberi hasil berbeda. `hitung_denda()`: buku Rp1.000/hari, majalah Rp500/hari dengan batas maksimal Rp10.000. `lama_pinjam()`: buku 14 hari, majalah 7 hari. `get_detail()` dan `jenis` juga berbeda per subclass. `Library.kembalikan_item()` memanggil `item.hitung_denda()` tanpa perlu tahu jenis item. |

Fitur tambahan: `@classmethod jumlah_item()` (atribut class), `__len__` pada `Library`, dan `format_rupiah()` untuk menampilkan nominal.

## Cara Menjalankan

```bash
cd tugas_perpustakaan
python main.py
```

Skrip `main.py` menjalankan 7 skenario: menambah item, katalog, pencarian, peminjaman dan status ketersediaan, polymorphism denda, encapsulation, dan abstract class.

## Screenshot Output

### 1. Menambah item

![Menambah item](screenshots/tambah.png)

### 2. Katalog

![Katalog](screenshots/katalog.png)

### Output lengkap — bagian 1–4: menambah item, katalog, pencarian, peminjaman

![Output bagian 1–4](screenshots/output_bagian_1-4.png)

### Output lengkap — bagian 5–7: polymorphism (denda), encapsulation, abstract class

![Output bagian 5–7](screenshots/output_bagian_5-7.png)
