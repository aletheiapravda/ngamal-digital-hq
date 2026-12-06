---
title: "Arsip Kegagalan Daily Activities: Awal Mula Team-Hub Ada"
date: 2026-12-06
tags:
  - evergreen
  - digital-notes
  - post-mortem
  - nextjs
  - supabase
  - team-hub
---

> **Catatan Arsip & *Personal Post-Mortem***  
> **Nama Proyek:** Daily Activities | **Periode:** Agustus – Oktober 2026 | **Status:** 🗄️ *Discontinued / Archived*  
> **Proyek Penerus:** [[craft/team-hub-01-overview|Team-Hub Workspace]]

Tidak semua proyek harus berhasil diselesaikan. Sebagian mungkin berhenti di tengah jalan, tetapi justru menjadi awal dari sesuatu yang lebih besar.

---

### Mengenal Daily Activities

Sekitar Agustus 2026, di tengah kesibukan mengerjakan proyek Latsar **[[craft/si-inuk|SI-INUK]]**, saya juga mulai mengembangkan sebuah aplikasi kecil bernama **Daily Activities**. Proyek ini saya kerjakan di sela-sela waktu, ketika perhatian dan energi sebagian besar masih tercurah untuk menyelesaikan SI-INUK.

**Daily Activities** merupakan aplikasi web yang dirancang untuk mencatat, mengatur, memantau, dan mendokumentasikan aktivitas harian. Gagasan utamanya cukup sederhana: menyediakan satu ruang digital bagi pengguna untuk mengelola berbagai kegiatan secara lebih teratur dan terdokumentasi.

Aplikasi ini dirancang agar aktivitas tidak sekadar menjadi daftar pekerjaan, tetapi juga memiliki informasi pendukung seperti waktu pelaksanaan, kategori, tingkat prioritas, status penyelesaian, lokasi kegiatan, hingga dokumen atau bukti pendukung (*evidence*).

Ide pengembangannya berangkat dari kebutuhan pribadi. Saya ingin memiliki sistem yang dapat membantu mengelola aktivitas sehari-hari, mencatat apa yang sudah dikerjakan, memantau pekerjaan yang belum selesai, serta menyimpan dokumentasi kegiatan dalam satu tempat.

Dalam proses pengembangannya, beberapa komponen aplikasi sudah berhasil dibangun—mulai dari halaman *login* dan pendaftaran akun, *dashboard*, manajemen aktivitas, pencarian dan penyaringan data, peta interaktif, unggah dokumen *evidence*, hingga fasilitas ekspor data. Dari sisi teknologi, aplikasi ini menggunakan **Next.js**, **React**, **TypeScript**, **Supabase** sebagai *backend* dan *database*, serta **Leaflet** dan **OpenStreetMap** untuk mendukung fitur pemetaan lokasi aktivitas.

Namun, proses pembuatannya membutuhkan waktu dan energi ekstra karena SI-INUK masih menjadi prioritas utama. Akibatnya, pengembangan Daily Activities berjalan secara bertahap dan tidak memperoleh perhatian penuh.

---

### Mengapa Daily Activities Berhenti dan Tidak Dilanjutkan?

Ada dua alasan utama yang membuat pengembangan Daily Activities akhirnya berhenti: persoalan teknis yang belum berhasil diselesaikan secara menyeluruh, serta fokus dan keterbatasan waktu karena harus menyelesaikan proyek Latsar SI-INUK.

#### A. Alasan Teknis

Salah satu tantangan terbesar dalam membangun Daily Activities adalah memastikan seluruh komponen aplikasi dapat bekerja sebagai satu sistem yang utuh. Secara tampilan, beberapa fitur sudah berhasil dibangun, tetapi dari sisi integrasi dan kesiapan sistem masih terdapat sejumlah kekurangan:

##### 1. Integrasi Backend dan Autentikasi
Daily Activities sangat bergantung pada **Supabase** untuk menangani proses *login*, pengelolaan *database*, dan penyimpanan dokumen. Namun, saya belum membangun mekanisme pemeriksaan konfigurasi Supabase secara memadai sebelum aplikasi menjalankan permintaan ke *backend*.

Selain itu, penanganan kesalahan pada beberapa proses asinkron (*asynchronous process*) juga belum optimal. Sebagai contoh, proses `signInWithPassword()` pada halaman *login* belum dibungkus dengan mekanisme `try/catch/finally` yang memadai untuk menangani kemungkinan kegagalan jaringan atau *exception*. Akibatnya, ketika komunikasi antara aplikasi dan *backend* mengalami masalah, halaman *login* menampilkan pesan kesalahan:

```text
Failed to fetch
```

<img src="/assets/dayli-activities.png" alt="Login Daily Activities" style="max-width:360px;width:100%;border-radius:10px;display:block;margin:1rem auto;" />

*Tangkapan layar halaman masuk Daily Activities saat menampilkan pesan galat `Failed to fetch`.*


Pesan tersebut menjadi salah satu kendala yang belum berhasil saya selesaikan waktu itu hingga proyek ini akhirnya dihentikan. Dampaknya, aplikasi secara tampilan terlihat sudah tersedia, tetapi belum dapat diandalkan ketika komunikasi dengan *backend* mengalami gangguan.

##### 2. Kekurangan Arsitektur dan Pemeliharaan Kode
Dalam proses pengembangan, saya masih menempatkan sebagian besar logika *dashboard* dalam satu file utama, yaitu `page.tsx`, yang memuat berbagai fungsi pengelolaan aktivitas, formulir, laporan, filter, dan *evidence*. Pendekatan ini memungkinkan pengembangan berlangsung lebih cepat pada tahap awal, namun seiring bertambahnya fitur struktur tersebut menjadi semakin sulit dipelihara.

| Aspek | Kondisi yang Ditemukan |
| :--- | :--- |
| **Struktur kode** | Sebagian besar logika *dashboard* berada dalam satu file `page.tsx` yang besar. |
| **Pemisahan komponen** | Logika aktivitas, formulir, laporan, dan *evidence* belum dipisahkan secara optimal. |
| **Pengelolaan error** | Penanganan kesalahan belum konsisten pada seluruh proses asinkron. |
| **Dokumentasi teknis** | `README` masih menggunakan dokumentasi bawaan Next.js. |
| **Migrasi database** | Belum tersedia berkas SQL *migration* dalam proyek. |
| **Automated testing** | Belum tersedia rangkaian *unit test* maupun *integration test*. |
| **Logging** | Belum terdapat sistem pencatatan kesalahan aplikasi yang terstruktur. |

Selain persoalan struktur kode, persoalan *database* juga menjadi tantangan tersendiri. Pada saat itu, saya masih dalam tahap mempelajari konfigurasi dan penulisan *Query SQL*, sehingga proses menyusun struktur tabel dan relasi sering kali harus melalui percobaan berulang dan bongkar pasang konfigurasi. Pengalaman ini menyadarkan saya bahwa membangun aplikasi bukan hanya tentang menulis kode pada sisi *frontend*—pemahaman tentang *backend*, *database*, autentikasi, relasi data, dan keamanan sistem merupakan bagian yang sama pentingnya.

#### B. Fokus Pengembangan SI-INUK

Alasan kedua—dan mungkin yang paling menentukan—adalah keterbatasan waktu dan fokus pengembangan. Pada periode tersebut, sekitar **90% waktu dan energi** saya tercurahkan untuk menyelesaikan proyek Latsar **[[craft/si-inuk|SI-INUK]]** sebagai tanggung jawab utama yang jauh lebih mendesak.

Daily Activities akhirnya hanya mendapatkan waktu pengembangan yang tersisa. Saya harus realistis dalam mengelola waktu dan sumber daya yang tersedia, sehingga saya memilih memusatkan perhatian pada SI-INUK terlebih dahulu dan perlahan menghentikan pembaruan Daily Activities.

---

### C. Team-Hub sebagai Alternatif: Dari Gagasan Pribadi Menuju Kebutuhan Tim

Menariknya, berhentinya Daily Activities justru menjadi awal munculnya gagasan lain. Saya mulai menyadari bahwa konsep pencatatan aktivitas yang saya bangun masih terlalu berorientasi pada kebutuhan individu, belum menjawab kebutuhan pengelolaan aktivitas secara kolektif dalam sebuah tim.

Dari pemikiran tersebut, muncul gagasan untuk mengembangkan aplikasi yang lebih luas: bukan hanya mencatat apa yang saya kerjakan, tetapi juga bagaimana pekerjaan dan aktivitas dapat dikelola, dipantau, serta dikoordinasikan bersama dalam sebuah tim. Gagasan inilah yang menjadi salah satu fondasi lahirnya **[[craft/team-hub-01-overview|Team-Hub]]** sekitar Oktober 2026—bersamaan dengan mulai disusunnya cetak biru **[[craft/pin-dinsosp3a|PIN DINSOSP3A]]**.

Daily Activities memang tidak dilanjutkan, tetapi gagasan dasarnya mengalami perubahan arah dari sistem pengelolaan aktivitas pribadi menjadi ruang kerja kolaborasi tim.

---

### D. Pembelajaran dan Nilai dari Sebuah Proyek yang Berhenti

1. **Ide yang baik harus diikuti perencanaan teknis yang baik** — Sejak awal perlu dipikirkan struktur *database*, autentikasi, hak akses, penyimpanan, dan arsitektur sistem, bukan hanya daftar fitur dan antarmuka.
2. **Fitur yang berhasil dibuat belum tentu berarti aplikasi siap digunakan** — Integrasi *frontend* dan *backend*, keamanan data, penanganan kesalahan, serta pengujian menyeluruh tidak boleh diabaikan.
3. **Pengelolaan aktivitas memiliki potensi pengembangan yang lebih luas** — Konsep dokumentasi aktivitas (waktu, kategori, prioritas, status, lokasi, dan *evidence*) menjadi bekal perspektif untuk sistem kolaboratif berikutnya.
4. **Tidak semua proyek harus dipaksakan untuk selesai** — Menghentikan pengembangan adalah keputusan rasional ketika prioritas berubah atau tersedia alternatif yang lebih tepat sasaran.
5. **Proyek yang berhenti tetap memiliki nilai** — Kode, rancangan, percobaan, dan kesalahan teknis tetap menjadi bagian berharga dari proses belajar.

---

### Penutup: Bukan Sekadar Kegagalan

Kini, **Daily Activities** menjadi salah satu arsip perjalanan saya dalam membangun aplikasi secara mandiri. Ia mengajarkan tentang keterbatasan teknis, pentingnya arsitektur sistem, dan pengelolaan prioritas. Lebih dari itu, proyek yang berhenti sebagai aplikasi ini justru menjadi titik awal lahirnya **[[craft/team-hub-01-overview|Team-Hub]]**.

| Ringkasan Arsip | Keterangan |
| :--- | :--- |
| **Nama Proyek** | Daily Activities |
| **Periode Pengembangan** | Agustus 2026 – sekitar Oktober 2026 |
| **Status** | *Discontinued / Archived* |
| **Alasan Penghentian** | Kendala teknis (*backend/auth* & arsitektur) serta perubahan prioritas pengembangan |
| **Proyek Pengganti** | [[craft/team-hub-01-overview|Team-Hub Workspace]] |

---

Kembali ke [[notes/index|Digital Notes]], telusuri seri [[craft/team-hub-01-overview|Team-Hub]], atau lihat peta keterkaitannya di [[knowledge-graph|Knowledge Graph]].
