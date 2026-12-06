---
title: "Membangun Ngamal's Digital Garden: Merancang Rumah Digital dari Nol"
tags:
  - evergreen
  - craft
  - digital-garden
  - engineering
---

> **Status Proyek:** 🌳 _Evergreen_ — Arsitektur inti telah selesai dibangun dan siap dipublikasikan secara luas.

Di tengah ramainya linimasa media sosial yang serba cepat dan artikel instan di internet, saya menginginkan sebuah sudut tenang di dunia maya—tempat di mana ide tidak sekadar lewat lalu tenggelam oleh tanggal terbit, melainkan dirawat, dihubungkan, dan ditumbuhkan seiring waktu.

Dari pemikiran itulah **Ngamal's Digital Garden** (`ngamal-digital-hq`) lahir. Alih-alih membuat blog tradisional yang kaku dan tersusun berdasarkan urutan kalender, saya memilih konsep **_Digital Garden_ (Taman Digital)** atau _Second Brain_ publik: sebuah ruang kerja terbuka tempat pemikiran mentah (_Seedling_), proyek yang sedang berkembang (_Budding_), hingga karya matang (_Evergreen_) saling terhubung layaknya jaringan saraf.

Berikut adalah perjalanan lengkap di balik layar bagaimana taman digital ini dibangun dari nol tanpa bergantung pada basis data yang rumit.

---

### Tahap 1: Menentukan Filosofi Desain & Identitas Visual

Sebelum menyentuh satu baris kode pun, langkah pertama adalah menetapkan arah estetika. Sebuah ruang baca yang nyaman harus menyingkirkan gangguan visual—bebas dari _pop-up_ yang mengganggu, bebas iklan, dan mengutamakan ruang kosong (_whitespace_) yang lega.

Saya merancang struktur navigasi *sidebar* kiri permanen layaknya ruang kerja arsitektural agar pengunjung dapat menjelajahi seluruh ekosistem pengetahuan dengan alur yang alami:

* **Home:** Dasbor utama yang menampilkan karya digital aktif beserta status pengembangan dan akses langsung menuju setiap aplikasi.
* **EXPLORE (Lima Ruang Eksplorasi):**
  * **Knowledge Graph:** Peta jaringan visual interaktif yang menghubungkan seluruh simpul catatan dan relasinya secara otomatis.
  * **Project Showcase:** Galeri karya nyata dan studi kasus rekayasa di balik aplikasi yang dibangun (seperti **SI-INUK**, **PIN DINSOSP3A**, dan **Team-Hub**).
  * **Ideas & Insights:** Kerangka gagasan payung dan pemikiran sistemik lintas proyek.
  * **Future Blueprint:** Peta jalan visi jangka panjang dan cetak biru integrasi sistem ke depan.
  * **Digital Notes:** Catatan teknis, proses pembelajaran, refleksi lapangan, hingga arsip evaluasi (*post-mortem*).
* **About & Contact:** Ruang perkenalan profil, perjalanan karier, serta kanal terbuka untuk berdiskusi dan berkolaborasi.

### Tahap 2: Membangun Mesin Situs di Ruang Kerja Cloud (_GitHub Codespaces_)

Untuk memastikan situs ini super cepat, ringan, dan bebas biaya pemeliharaan server bulanan, saya menggunakan **Quartz v5**—sebuah pembuat situs statis (_Static Site Generator_) yang dirancang khusus untuk taman digital dan kompatibel dengan format catatan Markdown (`[[wikilinks]]`).

Seluruh proses perakitan dilakukan sepenuhnya di lingkungan _cloud_ menggunakan **GitHub Codespaces**:

1. **Inisialisasi & Konfigurasi Inti:** Menyiapkan repositori `ngamal-digital-hq`, menyelaraskan lingkungan Node.js v22, serta mengatur identitas situs melalui berkas `quartz.config.yaml` agar menggunakan judul **Ngamal's Digital Garden**.
2. **Kalibrasi Pratinjau & Pemecahan Masalah Teknis:** Selama proses penyiapan di lingkungan _cloud_, saya melakukan pengujian jalur _port forwarding_ hingga menemukan alur kompilasi statis yang paling stabil untuk memverifikasi tampilan antarmuka, kolom pencarian instan, mode gelap/terang, dan fitur _Graph View_ interaktif.

---

### Tahap 3: Arsitektur Tanpa Basis Data (_Database-Free_) & Penyusunan Konten

Salah satu keputusan teknis terpenting dalam proyek ini adalah **tidak menggunakan basis data eksternal** (seperti SQL atau Supabase). Seluruh tulisan disimpan sebagai berkas teks murni berformat Markdown (`.md`) di dalam direktori `content/`.

Pendekatan ini membuat **Ngamal's Digital Garden** memiliki keunggulan jangka panjang:

- **Kecepatan Muat Instan:** Halaman langsung disajikan dalam bentuk HTML statis tanpa jeda kueri server.
- **Kepemilikan Penuh atas Tulisan:** Seluruh arsip pemikiran tersimpan rapi, portabel, dan aman di bawah kendali versi Git.
- **Sistem Kematangan Catatan (_Growth Stages_):** Setiap tulisan diberi penanda visual—🌱 _Seedling_, 🌿 _Budding_, hingga 🌳 _Evergreen_—agar pembaca tahu sejauh mana suatu gagasan telah berkembang.

---

### Tahap 4: Siap Menuju Publikasi Global (_Cloudflare Pages_)

Dengan seluruh struktur halaman, tautan internal, dan dokumentasi proyek yang telah terpasang rapi, tahap akhir dari fondasi ini adalah menghubungkan repositori GitHub ke **Cloudflare Pages**. Melalui alur _Continuous Deployment_, setiap kali saya menanam catatan baru atau memperbarui tulisan lama dari Codespaces, situs ini akan otomatis terbangun ulang dan langsung dapat diakses oleh siapa saja di seluruh dunia.

---

Selamat datang di **Ngamal's Digital Garden**—sebuah ruang yang akan terus bertumbuh seiring perjalanan belajar dan berkarya.

Kembali ke [[craft/index|Project Showcase]] atau mulai jelajahi [[index|Halaman Utama]].
