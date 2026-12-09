---
title: "PIN DINSOSP3A: Integrasi Data Spasial Bidang P3KA & Penyempurnaan Pop-Up Peta"
date: 2026-12-09
tags:
  - evergreen
  - project-showcase
  - web-gis
  - supabase
  - p3ka
  - pin-dinsosp3a
---

> **Log Progres & Rekayasa Sistem** — Dokumentasi pembaruan arsitektur kategori **Bidang P3KA**, penyesuaian *constraint* database PostgreSQL, penyederhanaan antarmuka *pop-up* peta, serta integrasi data kasus tahun 2026 pada aplikasi **[[craft/pin-dinsosp3a-integrasi-kobotoolbox|PIN DINSOSP3A]]**.

---

### Latar Belakang Pembaruan

Setelah sebelumnya mengintegrasikan pemetaan untuk **Bidang Dayasos**, **Bidang Rehsos**, dan **Bidang PSKB**, langkah selanjutnya pada 9 Desember 2026 adalah melengkapi cakupan pelayanan Dinas Sosial P3A Kabupaten Manggarai Barat dengan menghadirkan pemetaan spasial untuk **Bidang P3KA (Pemberdayaan Perempuan dan Perlindungan Anak)**.

Dua layanan utama yang dipetakan di seluruh 12 kecamatan Kabupaten Manggarai Barat beserta titik rujukan luar daerah adalah:
1. **Layanan AMPK (Anak yang Memerlukan Perlindungan Khusus)**
2. **Layanan Rujukan Lanjutan Bagi Korban Perempuan**

---


<div style="text-align: center; margin: 1.25rem 0;">
  <img src="/assets/pengambilan-data-bidang-p3ka.jpg" alt="Proses pengambilan data dari Bidang P3KA bersama Kak Pramarika Utami" style="max-width: 560px; width: 100%; height: auto; border-radius: 12px; border: 1px solid rgba(128,128,128,0.25); box-shadow: 0 4px 14px rgba(0,0,0,0.08);" />
  <p style="font-size: 0.85rem; color: var(--gray); margin-top: 0.45rem;"><em>Proses pengambilan data dari Bidang P3KA bersama Kak Pramarika Utami.</em></p>
</div>

### 1. Penyesuaian Skema Database Supabase (`CHECK Constraint`)

Saat pengujian unggah massal file Excel untuk **Bidang P3KA**, database Supabase sempat menolak transaksi karena aturan pembatasan lama (`lokasi_kegiatan_nama_bidang_check`) hanya mengizinkan daftar nama bidang awal. 

Agar sistem tetap lentur menerima data dari seluruh bidang di masa mendatang tanpa perlu membongkar struktur database berulang kali, dilakukan pembaruan kebijakan tabel di PostgreSQL:

```sql
ALTER TABLE public.lokasi_kegiatan
DROP CONSTRAINT IF EXISTS lokasi_kegiatan_nama_bidang_check;

ALTER TABLE public.lokasi_kegiatan
ADD CONSTRAINT lokasi_kegiatan_nama_bidang_check
CHECK (char_length(trim(nama_bidang)) > 0);
```

---

### 2. Standardisasi Format Excel & Pembersihan Titik Nol Kasus

Data rekapitulasi kasus lintas kecamatan yang semula memiliki dua baris *header* bertingkat dan sel kosong dirapikan menjadi format tabel datar satu baris *header* (`nama_lokasi`, `jumlah_kasus`, rincian jenis layanan, `tahun`, `latitude`, dan `longitude`).

Selain itu, diterapkan penyaringan otomatis pada lapisan peta sehingga **kecamatan dengan jumlah kasus `0` tidak ditampilkan sebagai pin di peta**, menjaga visualisasi tetap fokus hanya pada wilayah yang memiliki catatan layanan aktif.

---

### 3. Penyederhanaan Pop-Up Peta yang Ringkas & Informatif

Sebelumnya, rincian jenis pelayanan yang dipecah satu per satu ke bawah membuat kotak *pop-up* terlalu tinggi hingga terpotong layar serta ikut menampilkan layanan bernilai `0`. Antarmuka *pop-up* kini diperbarui menjadi ringkas dan mudah dibaca masyarakat:

* **Bidang:** P3KA
* **Jenis Kategori:** Layanan AMPK / Layanan Rujukan Lanjutan Bagi Korban Perempuan
* **Lokasi:** Nama Kecamatan (contoh: Komodo, Lembor, Sano Nggoang, Welak, dsb.)
* **Tahun Kegiatan:** 2026
* **Jumlah Kasus:** Total kasus aktif tercatat
* **Keterangan:** Rangkuman otomatis jenis layanan yang nilainya lebih dari nol (contoh: *Jenis layanan yang diterima: Rumah Aman (2 Kasus), Kesehatan (11 Kasus), Penegakan dan Bantuan Hukum (3 Kasus), Pendampingan (7 Kasus)*).

---

Kembali ke [[craft/index|Project Showcase]], baca catatan integrasi sebelumnya [[craft/pin-dinsosp3a-integrasi-kobotoolbox|PIN DINSOSP3A: Integrasi KoboToolbox]], atau jelajahi keterkaitannya di [[knowledge-graph|Knowledge Graph]].
