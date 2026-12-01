---
title: "Future Blueprint: Peta Jalan Pengembangan PIN DINSOSP3A"
tags:
  - future-blueprint
  - web-gis
  - manggarai-barat
  - public-service
---

> **Terkait dengan Karya:** [[craft/pin-dinsosp3a|PIN DINSOSP3A: Peta Informasi Publik & Pemetaan Spasial 12 Kecamatan Manggarai Barat]]

Dokumen ini merangkum cetak biru (_blueprint_) pengembangan jangka panjang untuk **PIN DINSOSP3A**—mengubahnya dari purwarupa pemetaan spasial di ruang pengembangan menjadi infrastruktur keterbukaan informasi layanan sosial yang hidup dan digunakan langsung oleh masyarakat Kabupaten Manggarai Barat.

---

### Fase 1: Migrasi Basis Data Penuh & Sinkronisasi Real-Time

Menghubungkan seluruh lapisan antarmuka yang telah dibangun (`App.jsx` dan `AdminDashboard.jsx`) ke infrastruktur produksi **Supabase**:

- **Skema Data Terpadu:** Mengaktifkan tabel relasional (`supabase/schema.sql`) untuk menyimpan rekap 2 tahun terakhir mengenai persebaran kegiatan, mitra kerja, Lembaga Kesejahteraan Sosial (LKS), riwayat penyaluran bantuan, dan status pendampingan.
- **Keamanan Berlapis (_Row Level Security_):** Memastikan masyarakat umum memiliki akses baca (_read-only_) yang cepat dan terbuka, sementara hak tulis dan impor CSV (`importCsvToSupabase.js`) terkunci eksklusif bagi administrator terautentikasi melalui `AuthContext`.

---

### Fase 2: Optimalisasi Performa Geospasial 12 Kecamatan

Karena cakupan batas administratif desa di 12 kecamatan (mulai dari kepulauan di **Komodo** hingga wilayah pegunungan di **Kuwus, Ndoso, dan Welak**) memiliki ukuran berkas _GeoJSON_ melampaui 4,5 MB, fokus berikutnya adalah efisiensi pemuatan peta:

- **Pemuatan Bertahap (_Lazy Loading_ & _Simplification_):** Menyederhanakan geometri poligon tanpa mengurangi akurasi batas desa serta memuat layer kecamatan sesuai area yang sedang diperbesar (_zoom_) pengguna.
- **Filter Multi-Dimensi untuk Publik:** Memudahkan warga maupun pemangku kebijakan menyaring peta berdasarkan tahun kegiatan, jenis bantuan sosial, kategori pendampingan, maupun sebaran LKS aktif per desa.

---

### Fase 3: Dasbor Analitik & Transparansi Berkelanjutan

- **Ringkasan Statistik Otomatis:** Menampilkan kartu ringkasan pemerataan bantuan dan pendampingan per kecamatan secara otomatis di samping peta interaktif.
- **Alur Pembaruan Berkala:** Menjadikan panel `AdminDashboard.jsx` sebagai standar pelaporan digital internal sehingga setiap program baru DINSOSP3A langsung tercatat di peta publik tanpa jeda waktu pelaporan manual.

---

Kembali ke [[future-blueprint/index|Future Blueprint]] atau lihat catatan teknis pembuatannya di [[craft/pin-dinsosp3a|Craft]].
