---
title: "PIN DINSOSP3A: Peta Informasi Publik & Pemetaan Spasial 12 Kecamatan Manggarai Barat"
tags:
  - seedling
  - craft
  - web-gis
  - engineering
  - manggarai-barat
---

> **Status Proyek:** 🌱 _Seedling_ — Masih berada di tahap pengembangan aktif dan pembelajaran di ruang _Codespaces_ (belum di-_deploy_ ke publik).

Transparansi dan kemudahan akses informasi publik atas layanan sosial di wilayah kepulauan serta pegunungan yang luas seperti Kabupaten Manggarai Barat membutuhkan penyajian data yang lebih visual daripada sekadar laporan tekstual. Dari kebutuhan itulah **PIN DINSOSP3A** dirancang—sebuah platform pemetaan digital interaktif berbasis web yang dibangun menggunakan **React, Vite, Tailwind CSS, dan Supabase**.

### Jendela Transparansi & Peta Layanan Publik

Secara fungsional, **PIN DINSOSP3A** hadir sebagai media bagi masyarakat luas (_public_) untuk menelusuri secara langsung jejak kerja dan jangkauan layanan **DINSOSP3A Kabupaten Manggarai Barat selama 2 tahun terakhir** di seluruh desa dan kecamatan, mencakup:

- **Persebaran Kegiatan:** Pemetaan titik lokasi seluruh program dan aktivitas yang telah dilaksanakan di lapangan.
- **Jejaring Mitra & Data LKS:** Informasi keterlibatan mitra kerja serta pemetaan data Lembaga Kesejahteraan Sosial (LKS) yang beroperasi di wilayah Manggarai Barat.
- **Riwayat Penyaluran Bantuan:** Transparansi data bantuan sosial yang pernah disalurkan ke berbagai titik desa/kelurahan.
- **Program Pendampingan:** Pemantauan program pendampingan sosial maupun perlindungan perempuan dan anak yang pernah maupun sedang berjalan.

Karena proyek ini sekaligus menjadi ruang eksplorasi teknis dalam mengolah data geospasial (_GeoJSON_) dan membangun sistem informasi publik terpadu, proses pengerjaannya saya dokumentasikan dalam empat tahap evolusi di lingkungan _GitHub Codespaces_.

---

### Tahap 1: Meletakkan Fondasi Geospasial & Integrasi Data 12 Kecamatan

Pada tahap pertama, fokus utama adalah menyatukan seluruh data batas administratif tingkat desa di Kabupaten Manggarai Barat ke dalam satu ekosistem aplikasi web yang terstruktur.

- **Pemetaan Lengkap 12 Kecamatan (`GeoJSON`):** Mengintegrasikan 12 berkas data spasial batas desa (`53.15.01` hingga `53.15.12`) yang mencakup seluruh kecamatan: **Macang Pacar, Kuwus, Lembor, Sano Nggoang, Komodo, Boleng, Welak, Ndoso, Lembor Selatan, Mbeliling, Pacar, dan Kuwus Barat**—dengan total data geospasial melampaui 4,5 MB.
- **Arsitektur Basis Data & Dasbor Awal:** Menyiapkan skema basis data (`supabase/schema.sql`), skrip migrasi data CSV ke Supabase (`importCsvToSupabase.js`), serta kerangka awal tampilan peta (`App.jsx` ~58 KB) dan panel pengelolaan (`AdminDashboard.jsx`).

---

### Tahap 2: Membangun Sistem Autentikasi & Navigasi Multi-Halaman

Memasuki tahap kedua, arsitektur aplikasi diperluas dari sekadar penampil peta tunggal menjadi sistem yang memisahkan akses informasi publik dan pengelolaan data internal oleh operator dinas.

- **Manajemen Sesi & Keamanan Akses:** Menambahkan modul autentikasi khusus (`AuthContext.jsx`, `authContext.js`, dan `useAuth.js`) agar pembaruan data kegiatan, bantuan, maupun LKS hanya dapat dilakukan oleh administrator yang berwenang.
- **Pengaturan Rute Aplikasi (`AppRouter.jsx`):** Struktur navigasi dipecah menggunakan _router_ tersendiri agar perpindahan antara peta publik, panel admin, dan detail data berjalan rapi.
- **Peningkatan Antarmuka & Impor Data:** Ukuran `App.jsx` bertumbuh menjadi ~62,7 KB, diiringi peningkatan signifikan pada gaya visual (`index.css` naik dari 18 KB ke 23,7 KB) dan penyempurnaan skrip impor data CSV.

---

### Tahap 3: Pendalaman Logika Peta & Penyempurnaan Gaya Visual

Pada tahap ketiga, pengembangan berfokus pada pengayaan interaksi di atas peta serta pematangan tampilan antarmuka pengguna agar mudah dipahami masyarakat umum.

- **Ekspansi Fitur Interaktif:** Ukuran kode inti pada `App.jsx` meningkat menjadi hampir **70 KB**, mencerminkan penambahan logika pengolahan layer wilayah, filter jenis kegiatan/bantuan, serta informasi detail per desa dan kecamatan.
- **Penyempurnaan Desain (_Styling_):** Berkas `index.css` kembali diperluas hingga melampaui **26,4 KB** untuk memastikan tata letak legenda, kontrol peta, dan panel informasi tetap nyaman dibaca di berbagai ukuran layar.

---

### Tahap 4: Kalibrasi Berkelanjutan & Penyelarasan Identitas PIN DINSOSP3A (Saat Ini)

Di fase keempat yang sedang berlangsung saat ini, **PIN DINSOSP3A** masih terus disempurnakan di dalam ruang pengembangan _GitHub Codespaces_ sebelum siap dirilis ke publik.

- **Pematangan Kode & Antarmuka:** Logika aplikasi di `App.jsx` kini telah melampaui **75,6 KB** dengan tata gaya visual (`index.css`) lebih dari **30 KB**, menandakan penyempurnaan detail visual, struktur identitas aplikasi, dan akurasi penyajian rekap aktivitas 2 tahun terakhir.
- **Iterasi Berkelanjutan:** Setiap pembaruan difokuskan untuk memastikan data geospasial tiap desa dan kecamatan dapat diakses secara responsif, akurat, dan informatif oleh masyarakat luas.

---

### Langkah Selanjutnya

Sebelum resmi di-_deploy_ ke internet, fokus berikutnya adalah mengoptimalkan performa pemuatan berkas _GeoJSON_ agar waktu muat peta semakin ringan, menyelesaikan pengujian penuh pada panel `AdminDashboard.jsx`, serta memastikan seluruh rekap data 2 tahun terakhir tervalidasi dengan baik.

---

Kembali ke [[craft/index|Project Showcase]] atau jelajahi catatan lainnya di [[mindmap/index|Knowledge Graph]].
