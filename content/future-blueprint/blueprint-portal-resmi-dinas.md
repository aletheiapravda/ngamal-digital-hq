---
title: "Future Blueprint: Portal Resmi Terpadu Dinas sebagai Rumah Besar Ekosistem Digital"
date: 2026-12-02
tags:
  - seedling
  - future-blueprint
  - govtech
  - public-service
  - manggarai-barat
---

> **Status Blueprint:** 🌱 *Seedling* (Rancangan Arsitektur Jangka Panjang)  
> **Gagasan Dasar:** [[mindmap/ekosistem-digital-pelayanan-sosial|Ekosistem Digital Pelayanan Sosial: Menghubungkan Data, Peta Spasial, dan Koordinasi Tim]]

Cetak biru ini memetakan rencana penyatuan seluruh inisiatif digital yang sedang dan telah dibangun ke dalam **satu situs induk resmi dinas**—sebuah gerbang tunggal (*Single Gateway*) yang melayani masyarakat, mitra kesejahteraan sosial, sekaligus pegawai internal.

---

### Arsitektur Satu Atap (Modular Portal Architecture)

Alih-alih mengganti aplikasi yang sudah berjalan, portal utama bertindak sebagai **rumah besar** yang mengintegrasikan empat lapisan layanan secara mulus:

1. **Lapisan Publik & Informasi Organisasi (Front-End Portal)**
   * Profil dinas, struktur organisasi, standar pelayanan publik, berita kegiatan terkini, serta layanan keterbukaan informasi publik (PPID).
   * Menggunakan domain resmi pemerintah daerah berakhiran `.go.id` untuk menjamin legitimasi dan kepercayaan publik.

2. **Lapisan Peta Informasi Spasial — Integrasi [[craft/pin-dinsosp3a-progres-50|PIN DINSOSP3A]]**
   * Tertanam langsung sebagai kanal transparansi kinerja lapangan yang menampilkan persebaran program, bantuan sosial, dan pendampingan di seluruh **12 kecamatan Kabupaten Manggarai Barat**.

3. **Lapisan Gerbang Mitra & Kelembagaan — Integrasi [[craft/si-inuk|SI-INUK]]**
   * Portal khusus bagi **Lembaga Kesejahteraan Sosial (LKS)** dan unsur **PSKS** untuk mendaftarkan profil kelembagaan, memperbarui data legalitas, dan melaporkan layanan secara mandiri.

4. **Lapisan Ruang Kerja Internal — Integrasi [[craft/team-hub-rilis-final|Team-Hub]]**
   * Akses masuk (*Single Sign-On*) terproteksi bagi pimpinan dan staf bidang untuk mengelola pembagian tugas, rapat koordinasi, notulensi, dan riwayat pelaksanaan kegiatan.

---

### Rincian Struktur Isi Portal Berdasarkan Kelompok Pengguna

Agar gerbang tunggal (*Single Gateway*) ini efektif dan tidak membingungkan pengunjung, seluruh isian portal dipetakan secara spesifik sesuai kebutuhan tiga kelompok pengguna utama:

| Kelompok Pengguna | Kanal / Modul | Rincian Isi & Fitur Utama |
| :--- | :--- | :--- |
| **Masyarakat Umum** | **Beranda & Layanan Publik** | Profil dinas, tugas fungsi 4 bidang (Rehabilitasi Sosial, Linjamsos, Dayasos, PPPA), katalog syarat & SOP layanan (rekomendasi DTKS/DTSEN, alat bantu disabilitas, adopsi, perlindungan perempuan & anak), kanal pengaduan, berita kegiatan, serta dokumen keterbukaan informasi (PPID). |
| **Publik & Pimpinan** | **Modul [[craft/pin-dinsosp3a-progres-50\|PIN DINSOSP3A]]** | Peta interaktif 12 kecamatan Kabupaten Manggarai Barat yang menampilkan sebaran program, penyaluran bantuan sosial, dan kegiatan pendampingan hingga tingkat desa/kelurahan beserta ringkasan statistik kinerja *real-time*. |
| **Mitra Sosial (LKS & PSKS)** | **Modul [[craft/si-inuk\|SI-INUK]]** | Direktori mitra terverifikasi (LKS, TKSK, TAGANA, PSM, Karang Taruna) serta gerbang *login* mandiri bagi pengurus lembaga untuk memperbarui profil kelembagaan, masa berlaku tanda daftar, dan laporan layanan tanpa harus datang fisik ke Labuan Bajo. |
| **Pegawai & Pimpinan Internal** | **Modul [[craft/team-hub-rilis-final\|Team-Hub]]** | Pintu masuk terproteksi (*Staff Login*) di sudut navigasi portal untuk pembagian tugas lintas bidang, penjadwalan rapat, pencatatan notulensi, serta pengunduhan rekap riwayat kinerja harian. |

---

### Peta Jalan Implementasi Bertahap

* **Fase 1 — Pematangan Modul Mandiri *(Saat Ini)*:** Menyelesaikan pengisian data lintas bidang pada **PIN DINSOSP3A**, menjaga keberlanjutan pemutakhiran data **SI-INUK**, dan membiasakan ritme kerja tim melalui **Team-Hub**.
* **Fase 2 — Penyeragaman Identitas & Basis Data:** Menyelaraskan struktur basis data di **Supabase** agar tabel lokasi kegiatan, data mitra LKS, dan rekap program saling terhubung tanpa duplikasi input.
* **Fase 3 — Peluncuran Portal Induk Terpadu:** Membangun halaman beranda resmi dinas yang menautkan seluruh modul ke dalam satu bilah navigasi terpadu dengan sistem autentikasi tunggal.

---

Kembali ke [[future-blueprint/index|Future Blueprint]] atau tinjau gagasan induknya di [[mindmap/ekosistem-digital-pelayanan-sosial|Ekosistem Digital Pelayanan Sosial]].
