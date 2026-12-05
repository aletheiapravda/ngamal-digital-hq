---
title: "SI-INUK: Sistem Integrasi Navigasi Unit Kesejahteraan Sosial (Latsar CPNS 2026)"
tags:
  - evergreen
  - craft
  - govtech
  - nextjs
  - supabase
  - manggarai-barat
---

> **Status Proyek:** 🌳 *Evergreen* — Telah diseminarkan, melewati sosialisasi internal & eksternal, dan aktif digunakan.  
> **Akses Aplikasi:** [si-inuk-ten.vercel.app](https://si-inuk-ten.vercel.app/)

Tidak ada inovasi teknologi yang lahir dari ruang hampa—semuanya selalu berawal dari keresahan nyata di lapangan. Bagi saya, keresahan itu muncul saat menjalankan tugas sebagai **Penyuluh Sosial Ahli Pertama** di **Dinas Sosial, Pemberdayaan Perempuan dan Perlindungan Anak (DINSOSP3A) Kabupaten Manggarai Barat**.

Di tengah luasnya tantangan kesejahteraan sosial di Manggarai Barat, data **Potensi dan Sumber Kesejahteraan Sosial (PSKS)**—seperti Lembaga Kesejahteraan Sosial (LKS), TKSK, LK3, TAGANA, PSM, hingga Karang Taruna—masih tersimpan secara manual dan tersebar di berbagai berkas terpisah. Akibatnya, proses pembaruan data menjadi lambat, rawan duplikasi, dan menyulitkan pengambilan keputusan cepat ketika masyarakat membutuhkan layanan.

Dari masalah nyata inilah **SI-INUK (Sistem Integrasi Navigasi Unit Kesejahteraan Sosial)** lahir—sebuah proyek yang awalnya saya rancang untuk memenuhi tugas **Aktualisasi Pelatihan Dasar (Latsar) CPNS Golongan III Angkatan 4 Tahun 2026** (periode **Agustus hingga Oktober 2026**), dan kini telah bertransformasi menjadi sistem informasi matang yang berstatus **Evergreen**.


> 📖 **Baca Kisah Lengkap di Balik Layar:** [[notes/refleksi-perjalanan-aktualisasi-si-inuk|Catatan Reflektif Perjalanan Aktualisasi: Dari Penugasan Hingga Terwujudnya SI-INUK]]


![Tampilan Dasbor Statistik & Peta Persebaran SI-INUK](/assets/dashboard-si-inuk.png)
*Tampilan Dasbor Utama SI-INUK — Menampilkan statistik layanan, peta persebaran spasial, dan rekap data Lembaga Kesejahteraan Sosial (LKS) Kabupaten Manggarai Barat.*

---

### Suka Duka Pemula: Belajar Pemrograman Sambil Praktik dari Nol
Membangun aplikasi web penuh (*full-stack*) dalam tenggat waktu Latsar CPNS yang ketat bukanlah hal mudah—terutama karena saat memulai proyek ini, **saya benar-benar seorang pemula yang belum memahami dunia pemrograman**.

Perjalanan ini menjadi ruang belajar intensif dengan dinamika suka dan duka yang tak terlupakan:
* **Duka & Tantangan Teknis:** Memahami struktur kode modern (*Next.js App Router*, *TypeScript*, dan skema relasional *PostgreSQL*) dari nol sering kali terasa membingungkan. Ada kalanya kode mengalami galat (*error*), skema tabel perlu dirombak berulang kali, hingga momen menegangkan ketika repositori GitHub sempat gagal terhubung ke Vercel saat proses *deployment*. Untuk menjaga keamanan hasil kerja keras dari risiko kode rusak, saya bahkan menerapkan disiplin pencadangan berkala hingga **8 versi *rebuild*** (`SI_INUK_REBUILD_1` sampai `8`).
* **Suka & Kepuasan Belajar Sambil Praktik (*Learning by Doing*):** Setiap baris kode yang akhirnya berhasil berjalan memberikan kepuasan tersendiri. Saat peta persebaran LKS Kabupaten Manggarai Barat (`manggarai-barat.geojson`) berhasil tampil interaktif, formulir pendaftaran digital berfungsi mulus, dan tanda daftar dinas dapat diunduh secara mandiri oleh lembaga, semua rasa lelah terbayar lunas.

---

### Alur Lengkap Pembuatan & Evolusi Arsitektur SI-INUK

#### 1. Konsultasi, Identifikasi Masalah, dan Perancangan Skema Data
Proyek dimulai pada awal September 2026 melalui konsultasi intensif bersama pimpinan, Mentor (Sekretaris DINSOSP3A), dan Kepala Bidang Pemberdayaan Sosial. Setelah memetakan akar masalah menggunakan analisis APKL dan *Fishbone*, saya merancang arsitektur basis data terstruktur di **Supabase** dengan **20 tabel relasional** (`profiles`, `lks`, `lks_legalitas`, `lks_sdm`, `lks_layanan`, `lks_pm`, `lks_sarpras`, `lks_tanda_daftar`, hingga referensi `wilayah`) serta penyimpanan dokumen digital (*Supabase Storage*).

#### 2. Perakitan Sistem di *GitHub Codespaces* (*8 Fase Iterasi*)
Seluruh proses penulisan kode dilakukan secara *cloud* di **GitHub Codespaces** menggunakan tumpukan teknologi modern: **Next.js, TypeScript, Tailwind CSS, Leaflet (Web-GIS), dan Supabase**:
* **Pemisahan Hak Akses (*Role-Based Access*):** Membangun dua gerbang kerja utama—**Dasbor Admin Dinas** (untuk verifikasi berkas, pemantauan statistik, ekspor PDF/Excel, dan penerbitan Tanda Daftar Dinas resmi) serta **Portal Mandiri LKS** (agar setiap lembaga dapat login dan memperbarui data identitas, legalitas, SDM, penerima manfaat, serta sarana prasarana mereka secara langsung).
* **Pemetaan Geospasial & Modul Ekosistem PSKS:** Mengintegrasikan peta sebaran wilayah Kabupaten Manggarai Barat (`psks-map.tsx`) serta menyiapkan kerangka modular untuk **6 pilar PSKS** (LKS, LK3, TKSK, TAGANA, Karang Taruna, dan PSM).

#### 3. *Deployment* Produksi & Uji Coba 30 Skenario
Setelah mengatasi kendala integrasi repositori, aplikasi resmi dipublikasikan melalui **Vercel** di alamat **[si-inuk-ten.vercel.app](https://si-inuk-ten.vercel.app/)**. Sebelum diperkenalkan ke publik, sistem diuji secara ketat melalui **30 skenario pengujian fungsional** (mulai dari validasi keamanan login, pengunggahan dokumen PDF, filter kecamatan, hingga responsivitas di ponsel dan komputer) dengan hasil **100% berhasil** pada seluruh fitur inti LKS.

---

### Dari Ruang Seminar Menuju Implementasi Nyata di Lapangan
Keberhasilan SI-INUK tidak berhenti pada layar kode, melainkan telah melewati rangkaian validasi kelembagaan dan lapangan:

1. **Seminar Laporan Aktualisasi Latsar CPNS:** Rancangan dan hasil implementasi SI-INUK berhasil dipertanggungjawabkan dan diseminarkan di hadapan Coach, Mentor, dan Penguji dari BPSDMD Provinsi Nusa Tenggara Timur.
2. **Sosialisasi Internal di DINSOSP3A Manggarai Barat (23 September 2026):** Dipresentasikan langsung di hadapan pimpinan dan seluruh staf DINSOSP3A untuk menghimpun masukan teknis dan menyelaraskan alur kerja dinas. Evaluasi internal menunjukkan mayoritas peserta memahami cara kerja sistem dan mendukung penuh penerapannya di lingkungan dinas.

   ![Sosialisasi Internal SI-INUK di DINSOSP3A Manggarai Barat](/assets/sosialisasi-internal-dinsosp3a.jpg)
   *Dokumentasi Sosialisasi Internal SI-INUK di hadapan pimpinan dan staf DINSOSP3A Kabupaten Manggarai Barat (23 September 2026).*

3. **Sosialisasi Eksternal bagi Para PSKS Kabupaten Manggarai Barat (10 Oktober 2026):** Diperkenalkan dan didemonstrasikan langsung di Aula Nakertrans Kabupaten Manggarai Barat kepada perwakilan **LKS, TKSK, LK3, dan unsur PSKS lainnya**. Survei umpan balik menunjukkan **81,8% responden menilai SI-INUK sangat relevan** dengan kebutuhan pemutakhiran data PSKS dan mudah digunakan.

---


   ![Sosialisasi Eksternal SI-INUK bagi Para PSKS Kabupaten Manggarai Barat](/assets/sosialisasi-eksternal-psks.jpg)
   *Dokumentasi Sosialisasi Eksternal dan demonstrasi aplikasi SI-INUK bersama para unsur PSKS Kabupaten Manggarai Barat (10 Oktober 2026).*

### Status Saat Ini (*Evergreen*)
Kini, **SI-INUK** telah melewati masa tugas Latsar dan berdiri sebagai sistem yang matang (**🌳 Evergreen**)—menjadi fondasi digitalisasi layanan kesejahteraan sosial di Kabupaten Manggarai Barat yang siap dikembangkan lebih luas ke seluruh modul PSKS di masa mendatang.

---

Kembali ke [[craft/index|Project Showcase]] atau jelajahi karya lainnya di [[index|Ngamal's Digital Garden]].

---

### Dokumentasi Teknis Terkait
- [[notes/catatan-database-si-inuk|Catatan Database SI-INUK: Arsitektur Backend, Model Relasional, & Keamanan RLS]]
- [[notes/development-journey-si-inuk|Development Journey SI-INUK: Dari Pemetaan Wilayah Menuju Layanan Digital Terpadu]]
