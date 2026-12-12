# DOKUMENTASI DATABASE KAS KELAS

## 1. Database yang Digunakan

Aplikasi KAS KELAS menggunakan SQLite sebagai sistem manajemen database untuk menyimpan data siswa, pembayaran kas, serta transaksi pemasukan dan pengeluaran.

Nama file database: `kas_kelas.db`

## 2. Struktur Tabel

### A. Tabel students

Digunakan untuk menyimpan informasi siswa.

| Nama Kolom | Tipe Data | Keterangan |
|---|---|---|
| id | INTEGER | Primary Key, Auto Increment |
| name | TEXT | Nama siswa, wajib diisi |
| npm | TEXT | NPM siswa, wajib diisi dan unik |
| class_name | TEXT | Nama kelas, wajib diisi |

### B. Tabel payments

Digunakan untuk menyimpan informasi pembayaran kas siswa.

| Nama Kolom | Tipe Data | Keterangan |
|---|---|---|
| id | INTEGER | Primary Key, Auto Increment |
| student_id | INTEGER | Foreign Key yang mengacu ke students.id |
| month | TEXT | Periode pembayaran |
| amount | INTEGER | Nominal pembayaran, default 10000 |
| status | TEXT | Status pembayaran, default Belum Bayar |
| paid_at | TEXT | Tanggal pembayaran |

### C. Tabel transactions

Digunakan untuk menyimpan transaksi pemasukan dan pengeluaran kas kelas.

| Nama Kolom | Tipe Data | Keterangan |
|---|---|---|
| id | INTEGER | Primary Key, Auto Increment |
| type | TEXT | Jenis transaksi |
| description | TEXT | Keterangan transaksi |
| amount | INTEGER | Nominal transaksi |
| transaction_date | TEXT | Tanggal transaksi |

## 3. Relasi Antar Tabel

Tabel `students` berhubungan dengan tabel `payments` melalui kolom `id` pada tabel students dan `student_id` pada tabel payments.

Satu siswa dapat memiliki beberapa catatan pembayaran kas sesuai periode pembayaran.

Tabel `transactions` digunakan secara terpisah untuk mencatat pemasukan dan pengeluaran kelas.

## 4. Pengelolaan Database

Database dikelola menggunakan SQLite melalui library `sqlite3` pada Python.

Pembuatan tabel dilakukan menggunakan perintah SQL `CREATE TABLE IF NOT EXISTS` dalam fungsi `init_db()` pada file `backend/app.py`.

## 5. Kesimpulan

Struktur database KAS KELAS terdiri dari tiga tabel utama, yaitu students, payments, dan transactions. Ketiga tabel tersebut mendukung pengelolaan data siswa, pembayaran kas, serta pencatatan transaksi keuangan kelas.
