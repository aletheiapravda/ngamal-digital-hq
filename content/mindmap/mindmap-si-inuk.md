---
title: "MindMap: Ekosistem, Alur Proses & Arsitektur Sistem SI-INUK"
tags:
  - evergreen
  - mindmap
  - govtech
  - supabase
  - manggarai-barat
---

> **Terkait dengan Karya:** [[craft/si-inuk|SI-INUK: Sistem Integrasi Navigasi Unit Kesejahteraan Sosial]] | **Cetak Biru:** [[future-blueprint/blueprint-si-inuk|Blueprint Lengkap SI-INUK]]

Peta pikiran (*MindMap*) ini merangkum struktur sistem, alur kerja pengguna, dan arsitektur basis data **SI-INUK** yang dibangun untuk mengintegrasikan data **Potensi dan Sumber Kesejahteraan Sosial (PSKS)** di Kabupaten Manggarai Barat.

---

### Peta Konsep Utama (MindMap SI-INUK)

```text
                       [ SI-INUK: PUSAT DATA PSKS MANGGARAI BARAT ]
                                            │
        ┌───────────────────────────────────┼───────────────────────────────────┐
        ▼                                   ▼                                   ▼
1. EKOSISTEM 6 MODUL PSKS         2. ALUR KERJA & PERAN PENGGUNA      3. ARSITEKTUR & DATABASE (20 TABEL)
├── LKS (Aktif - Utama)           ├── ROLE: LKS / OPERATOR PSKS       ├── Next.js (App Router + TypeScript)
├── LK3 (Siap Dikembangkan)       │   ├── Login Portal Mandiri        ├── Leaflet Web-GIS (GeoJSON Mabar)
├── TKSK (Tahap Lanjutan)         │   ├── Isi 6 Modul Profil Lembaga  └── Supabase (PostgreSQL + Storage)
├── TAGANA (Tahap Lanjutan)       │   └── Unduh Tanda Daftar Dinas        ├── Identitas & Workflow (`lks`, `profiles`)
├── Karang Taruna (Lanjutan)      └── ROLE: ADMIN DINSOSP3A               ├── Legalitas & SDM (`lks_legalitas`, `lks_sdm`)
└── PSM (Tahap Lanjutan)              ├── Verifikasi & Validasi Berkas    ├── Layanan 5 Dimensi (`lks_layanan_*`)
                                      ├── Terbitkan PDF Tanda Daftar      ├── Penerima Manfaat (`lks_pm_*`)
                                      └── Monitoring Peta & Ekspor Data   └── Sarpras & Dokumen (`lks_sarpras`, `lks_documents`)
```

---

### Alur Proses & Penggunaan Sistem (End-to-End Workflow)

#### A. Alur Penggunaan bagi Lembaga Kesejahteraan Sosial (Role: LKS)
1. **Autentikasi Aman:** Pengurus LKS masuk ke portal `si-inuk-ten.vercel.app/login` menggunakan akun email resmi yang telah didaftarkan oleh admin dinas.
2. **Pengisian 6 Pilar Data Kelembagaan:**
   * **Identitas & Lokasi (`lks`):** Mengisi nama lembaga, kontak aktif, serta menandai titik koordinat lokasi lembaga pada peta interaktif Kabupaten Manggarai Barat (`location-picker`).
   * **Legalitas (`lks_legalitas`):** Mencatat nomor akta pendirian, status badan hukum, AD/ART, dan NPWP.
   * **Sumber Daya Manusia (`lks_sdm`):** Mendata struktur kepengurusan dan status sertifikasi pekerja sosial.
   * **Cakupan Layanan (`lks_layanan`):** Memetakan jenis pelayanan, sasaran, permasalahan sosial yang ditangani, sistem layanan, serta wilayah kecamatan/desa binaan.
   * **Penerima Manfaat (`lks_pm`):** Melaporkan jumlah penerima manfaat (laki-laki & perempuan), riwayat pembinaan, dan bantuan yang diterima.
   * **Sarana & Prasarana (`lks_sarpras`):** Mengunggah foto dokumentasi kantor, ruang layanan, dan alat transportasi (`Supabase Storage`).
3. **Pengajuan & Unduh Tanda Daftar Dinas (`lks_tanda_daftar`):** Setelah seluruh modul lengkap, status berubah dari *Draft* menjadi *Diajukan*. Begitu disetujui dinas, LKS dapat langsung mengunduh berkas resmi **Tanda Daftar Dinas (TDD)** dari dasbor mereka.

#### B. Alur Penggunaan bagi Dinas Sosial P3A (Role: Admin Dinas)
1. **Pusat Kendali Statistik (*Dashboard Ringkasan*):** Memantau jumlah total LKS terdaftar, persentase kesiapan data tiap modul (Legalitas, SDM, Layanan, Sarpras), dan status modul PSKS aktif secara *real-time*.
2. **Pemetaan Geospasial (*Peta Persebaran*):** Melihat sebaran titik lokasi LKS di atas peta satelit/jalan Kabupaten Manggarai Barat yang dilengkapi filter kecamatan, status akreditasi, dan status TDD.
3. **Verifikasi & Penerbitan TDD:** Memeriksa kelengkapan dokumen PDF yang diunggah LKS, memvalidasi keabsahan data, lalu mengunggah dokumen **Tanda Daftar Dinas resmi** untuk diterbitkan ke akun lembaga.
4. **Pelaporan Instan:** Mengekspor rekapitulasi data terverifikasi langsung ke format **PDF** maupun **Excel** untuk kebutuhan perencanaan program dan pelaporan pimpinan.

---

Kembali ke [[mindmap/index|Knowledge Graph]] atau baca rencana jangka panjangnya di [[future-blueprint/blueprint-si-inuk|Future Blueprint SI-INUK]].
