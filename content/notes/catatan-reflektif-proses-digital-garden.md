---
title: "Dari Pemula ke Full-Stack: Catatan Reflektif Merakit Taman Digital & PIN DINSOSP3A"
date: 2026-12-02
tags:
  - evergreen
  - digital-notes
  - learning-journey
  - reflection
---

> **Status Catatan:** 🌳 *Evergreen* — Refleksi perjalanan teknis membangun ekosistem kerja digital dari nol tanpa latar belakang *coding*.

Membangun **Ngamal's Digital Garden** sekaligus mengantarkan **PIN DINSOSP3A** hingga siap disosialisasikan bukan perjalanan yang lurus dan mulus. Sebagai pemula yang belajar langsung lewat praktik lapangan, ada banyak momen ketika layar terminal memunculkan pesan *error* yang membingungkan, tata letak situs berantakan setelah pembaruan, hingga fitur sederhana yang terasa begitu rumit untuk ditaklukkan.

Namun, justru di balik kerumitan itulah tersimpan proses belajar yang paling berharga.

---

### 1. Menata Rumah Digital di Balik Layar (`Quartz v5` & Codespaces)
Tidak seperti platform blog instan, mengelola taman digital berbasis **Quartz v5** di dalam **GitHub Codespaces** menuntut ketelitian pada struktur kode statis.
* **Drama Sidebar & Navigasi:** Mulai dari menu *sidebar* yang menghilang saat digulir, judul yang terpotong di bagian atas layar, hingga penataan ulang menu agar tampil elegan dengan deskripsi singkat dan *dropdown* **EXPLORE** yang interaktif.
* **Ketelitian Kecil yang Berdampak Besar:** Satu potongan skrip yang keliru saat ditempel ke terminal sempat mematikan tombol pencarian dan mode gelap, sebelum akhirnya dipulihkan dan dirapikan kembali. Dari sini saya belajar bahwa membangun sistem berarti berani membongkar, menguji, dan merapikan ulang detail hingga terasa nyaman digunakan.

### 2. Menjaga Sejarah Proses Tetap Hidup
Dalam taman digital ini, saya memilih untuk tidak menghapus catatan lama ketika sebuah proyek berkembang. 
* Riwayat **Team-Hub** saat masih berada di fase uji coba 90% tetap dibiarkan utuh, berdampingan dengan catatan rilis terbarunya saat mencapai **100% siap pakai (*v1.0*)**.
* Begitu pula dengan **PIN DINSOSP3A**, catatan perancangan awal tetap tersimpan rapi di samping catatan progres **50%** saat kerangka aplikasi berhasil ditayangkan di Cloudflare untuk persiapan sosialisasi internal. Bagi saya, rekam jejak proses sama berharganya dengan hasil akhir.

### 3. Teka-Teki *Deploy* & Koneksi Basis Data (*Cloudflare Pages* & *Supabase*)
Bagian yang paling menguji kesabaran justru terjadi saat menyambungkan aplikasi **PIN DINSOSP3A** ke jaringan publik:
* **Menemukan Jalur yang Tepat:** Sempat tertahan di jalur *Cloudflare Workers* sebelum akhirnya berpindah ke **Cloudflare Pages** dan resmi mengudara di **[pin-dinsosp3a.pages.dev](https://pin-dinsosp3a.pages.dev/)**.
* **Memecahkan Pesan `Failed to fetch`:** Mulai dari mendaftarkan alamat situs pada *URL Configuration*, mengganti kunci API format baru menjadi kunci klasik `eyJhbGci...`, menyetel kebijakan keamanan tabel (*RLS Policy*), hingga melacak perbedaan karakter URL sampai akhirnya pintu **Dashboard Admin** terbuka mulus.

---

### Pelajaran Utama Hari Ini
Apa yang awalnya terasa rumit—mengelola repositori GitHub, menjalankan skrip otomatisasi di terminal Linux, mengatur *build pipeline* di Cloudflare, hingga mengonfigurasi autentikasi PostgreSQL di Supabase—ternyata dapat dipelajari langkah demi langkah asalkan tidak berhenti saat menemui galat pertama.

Kini kerangka sistemnya sudah berdiri. Tugas berikutnya beralih dari layar kode ke koordinasi nyata di lapangan: menghimpun dan mengunggah data program kegiatan lintas bidang agar teknologi ini benar-benar memberi manfaat bagi pelayanan publik.

---

Kembali ke [[craft/index|Project Showcase]] atau jelajahi jaringan catatan lainnya di [[mindmap/index|Knowledge Graph]].
