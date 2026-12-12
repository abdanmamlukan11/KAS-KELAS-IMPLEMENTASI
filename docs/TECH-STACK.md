# TECH STACK DAN ARSITEKTUR SISTEM KAS KELAS

## 1. Teknologi yang Digunakan

| Teknologi      | Implementasi                                   |
| -------------- | ---------------------------------------------- |
| Python         | Bahasa pemrograman backend                     |
| Flask          | Framework untuk membangun backend dan REST API |
| SQLite         | Database untuk menyimpan data aplikasi         |
| HTML5          | Struktur halaman aplikasi                      |
| CSS3           | Pengaturan tampilan dan desain                 |
| JavaScript     | Logika interaksi aplikasi                      |
| Vue.js 3       | Pengelolaan tampilan frontend                  |
| Flask-CORS     | Mendukung komunikasi frontend dan backend      |
| PythonAnywhere | Platform hosting backend                       |

## 2. Arsitektur Sistem

Aplikasi KAS KELAS menggunakan pemisahan frontend dan backend.

- **Frontend:** Menampilkan halaman aplikasi dan menangani interaksi pengguna.
- **Backend:** Memproses permintaan melalui REST API menggunakan Flask.
- **Database:** SQLite digunakan untuk menyimpan data aplikasi.
- **Hosting:** Backend ditempatkan pada PythonAnywhere.

## 3. Alur Komunikasi

1. Pengguna membuka aplikasi melalui browser.
2. Frontend mengirim permintaan ke backend.
3. Backend memproses permintaan menggunakan Flask.
4. Backend membaca atau memperbarui data pada SQLite.
5. Backend mengirimkan respons dalam format JSON.
6. Frontend menampilkan hasil kepada pengguna.

## 4. Platform Penggunaan

KAS KELAS merupakan aplikasi berbasis web yang dapat diakses melalui browser komputer, laptop, maupun perangkat Android.

## 5. Tujuan Implementasi

Teknologi tersebut digunakan untuk membangun aplikasi pengelolaan kas kelas yang terstruktur, mempermudah pencatatan transaksi, dan membantu penyusunan laporan keuangan kelas.
