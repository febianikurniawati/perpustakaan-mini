# Perpustakaan Mini

## Identitas Mahasiswa
- Nama  : FEBIANI KURNIAWATI
- NPM   : 2371020071
- Kelas : B

## Tautan
- Repositori GitHub : https://github.com/febianikurniawati/perpustakaan-mini.git
- Video Tutorial    : (https://drive.google.com/file/d/1s7cLdqmwOw58h1BmAlab7qcWdAwupqB3/view?usp=drivesdk)

## Deskripsi
Aplikasi web sederhana untuk mengelola koleksi perpustakaan (buku dan majalah).
Data disimpan di database SQLite dan diakses melalui REST API berformat JSON.

## Teknologi
Python, Flask, SQLite, HTML/JavaScript, Docker

## Penerapan OOP
- Encapsulation: atribut private pada class `Item`
- Inheritance: `Buku` dan `Majalah` mewarisi `Item`
- Polymorphism: method `deskripsi()` dioverride di tiap class

## Cara Menjalankan dengan Docker
    docker build -t perpustakaan-mini .
    docker run -p 5000:5000 perpustakaan-mini

Lalu buka http://localhost:5000

## Daftar Endpoint
| Method | URL | Fungsi |
|---|---|---|
| GET | /api/items | Lihat semua koleksi |
| GET | /api/items/{id} | Lihat satu koleksi |
| POST | /api/items | Tambah koleksi |
| DELETE | /api/items/{id} | Hapus koleksi |
| GET | /api/statistik | Jumlah koleksi per tahun |

## Penanganan Error
- 400 Bad Request: input kosong atau tipe data salah
- 404 Not Found: data tidak ditemukan
- 500 Internal Server Error: kesalahan tak terduga di server
