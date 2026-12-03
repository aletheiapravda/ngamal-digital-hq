---
title: "PIN DINSOSP3A (Progres 50%): Kerangka Aplikasi Siap & Agenda Pengisian Data Lintas Bidang"
date: 2026-12-02
tags:
  - budding
  - craft
  - web-gis
  - public-service
  - manggarai-barat
---

> **Status Proyek:** 🌿 *Budding* (Progres 50% — Kerangka Sistem Terpasang & Pratinjau Sosialisasi Internal)  
> **Akses Pratinjau Live (Cloudflare Pages):** [pin-dinsosp3a.pages.dev](https://pin-dinsosp3a.pages.dev/)  
> **Catatan Awal Perancangan:** [[craft/pin-dinsosp3a|PIN DINSOSP3A: Peta Informasi Publik & Pemetaan Spasial 12 Kecamatan Manggarai Barat]]  
> **Cetak Biru Jangka Panjang:** [[future-blueprint/blueprint-pin-dinsosp3a|Future Blueprint: Peta Jalan Pengembangan PIN DINSOSP3A]]

Setelah merampungkan struktur pemetaan spasial 12 kecamatan di Kabupaten Manggarai Barat dan konektivitas basis data **Supabase**, pengembangan **PIN DINSOSP3A** memasuki tonggak **50% kesiapan** dan resmi ditayangkan dalam versi pratinjau publik melalui **[pin-dinsosp3a.pages.dev](https://pin-dinsosp3a.pages.dev/)**.

---

### Kondisi Sistem Saat Ini (50%)

#### 1. Kerangka Aplikasi Sudah Terbangun & Live di Cloudflare
* **Infrastruktur & Antarmuka Siap Pakai:** Seluruh kerangka utama aplikasi—mulai dari peta interaktif batas desa/kecamatan Kabupaten Manggarai Barat, filter wilayah, dasbor statistik, hingga halaman administrasi yang terhubung ke **Supabase**—telah terpasang dan dapat diakses langsung melalui peramban.
* **Data Masing-Masing Bidang Belum Terisi:** Meskipun kerangka sistemnya sudah siap digunakan, **data aktual dari masing-masing bidang di lingkungan DINSOSP3A saat ini belum terisi**. Versi *deploy* ini sengaja ditayangkan terlebih dahulu agar **Pimpinan dan sesama pegawai DINSOSP3A** dapat melihat bentuk nyata serta alur kerja sistem secara langsung dalam sesi sosialisasi internal.

---

### Tugas & Fokus ke Depan (Menuju 100%)
Setelah sesi sosialisasi bersama Pimpinan dan rekan pegawai, agenda utama berikutnya adalah **pengisian dan pemutakhiran data secara menyeluruh** agar peta informasi publik benar-benar mencerminkan kinerja dinas di lapangan:

* **Inventarisasi & Unggah Data Lintas Bidang:** Memastikan seluruh data **program kerja, kegiatan lapangan, mitra pelaksana (seperti LKS dan unsur PSKS), penyaluran bantuan sosial, kegiatan pendampingan, serta layanan kesejahteraan sosial lainnya** dari setiap bidang diunggah ke dalam sistem **PIN DINSOSP3A**.
* **Validasi Spasial & Publikasi Terbuka:** Memverifikasi ketepatan titik lokasi desa/kecamatan pada setiap kegiatan yang masuk sebelum dibuka secara luas sebagai sarana keterbukaan informasi publik bagi masyarakat Kabupaten Manggarai Barat.

---

### Perkembangan Terkini: Integrasi Data Lapangan KoboToolbox & Pemutakhiran Lintas Bidang *(🌿 Budding — Sedang Berjalan)*

> **Status Saat Ini:** Proses integrasi dan pengunggahan data masih aktif berjalan secara bertahap seiring masuknya rekap pendataan dari masing-masing bidang.

Setelah kerangka aplikasi **PIN DINSOSP3A** resmi mengudara dan pintu administrasi terhubung penuh dengan basis data **Supabase**, pengembangan memasuki fase paling krusial: **menghidupkan peta informasi publik dengan data nyata hasil kerja lapangan**.

#### 1. Jembatan Integrasi dari Pendataan Lapangan (`KoboToolbox`)
Selama ini, hasil pemantauan lapangan—seperti laporan kunjungan rumah (*home visit*) oleh para **Pendamping ODGJ**—dikumpulkan menggunakan platform **KoboToolbox**. Agar data mentah tersebut siap ditayangkan di peta publik tanpa mengorbankan keamanan informasi, dibangun alur pengolahan data sebelum diunggah:
* **Penyaringan Data Pribadi (*Data Sanitization*):** Menghapus kolom sensitif seperti NIK, Nomor KK, tanggal lahir lengkap, serta tautan foto mentah KoboToolbox agar keterbukaan informasi tetap mematuhi perlindungan data pribadi penerima manfaat.
* **Validasi & Koreksi Koordinat Spasial:** Memisahkan titik koordinat GPS lapangan ke dalam format standar (`latitude` dan `longitude`) serta melengkapi titik lokasi yang belum memiliki koordinat presisi menggunakan titik pusat desa/kecamatan di Kabupaten Manggarai Barat.


![Dasbor Proyek Pendataan Lapangan di KoboToolbox](/assets/kobotoolbox-pendataan-lapangan.png)
*Antarmuka proyek pendataan lapangan di KoboToolbox (Pendataan LKS Bidang Dayasos dan Pendataan Hasil Home Visit ODGJ) sebagai sumber data mentah sebelum proses sanitasi dan pemetaan.*

#### 2. Ekspansi Kategori & Pengunggahan Data Bidang Rehsos dan Dayasos
Untuk mengakomodasi keragaman layanan di lingkungan **DINSOSP3A Kabupaten Manggarai Barat**, struktur unggahan dan filter peta diperluas agar setiap subkategori kegiatan tersimpan secara terpisah tanpa saling menimpa:
* **Bidang Pemberdayaan Sosial (Dayasos):** Telah mulai diisi dengan data kelembagaan **Lembaga Kesejahteraan Sosial (LKS)** dan **Komunitas Adat Terpencil (KAT)**, serta disiapkan untuk unsur **TKSK**, **LK3**, dan **TMP**.
* **Bidang Rehabilitasi Sosial (Rehsos):** Dilengkapi dengan 9 kategori layanan spesifik (*Pendamping ODGJ, Penyediaan Permakanan, Alat Bantu, Bimsos, BFMST, Rujukan, LUT, AT,* dan *PDT*), diawali dengan integrasi **105 data kunjungan pendampingan ODGJ** lintas kecamatan.


![Tampilan Peta Utama PIN DINSOSP3A dengan Titik Sebaran Lintas Bidang](/assets/peta-utama-pin-dinsosp3a.png)
*Hasil integrasi data lapangan pada Peta Gabungan PIN DINSOSP3A — Menampilkan klaster sebaran kegiatan dan layanan sosial di seluruh wilayah Kabupaten Manggarai Barat.*

#### 3. Fokus Proses yang Sedang Berjalan
Saat ini, proses **pembersihan berkas, verifikasi koordinat, dan pengunggahan data kegiatan 2 tahun terakhir dari tiap bidang masih terus berlangsung**. Setiap berkas yang selesai divalidasi langsung diunggah melalui Dashboard Admin sehingga sebaran layanan sosial di 12 kecamatan Kabupaten Manggarai Barat semakin lengkap dan akurat dari hari ke hari.

---

Kembali ke [[craft/index|Project Showcase]] atau telusuri [[future-blueprint/blueprint-pin-dinsosp3a|Future Blueprint PIN DINSOSP3A]].
