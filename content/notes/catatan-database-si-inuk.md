---
title: "Catatan Database SI-INUK: Arsitektur Backend, Model Relasional, & Keamanan RLS"
date: 2026-12-05
tags:
  - evergreen
  - digital-notes
  - database
  - supabase
  - nextjs
  - security
---

> **Catatan Teknis Sistem** — Dokumentasi arsitektur *backend*, skema relasional PostgreSQL, manajemen sesi, kebijakan *Row Level Security* (RLS), dan penyimpanan dokumen privat pada aplikasi **[[craft/si-inuk|SI-INUK]]**.

---

### Abstrak

**SI-INUK** dibangun sebagai aplikasi **Next.js** yang menggunakan **Supabase** sebagai layanan *backend* terkelola. Lapisan *backend* mencakup **PostgreSQL** untuk data terstruktur, **Supabase Auth** untuk identitas dan sesi pengguna, **Row Level Security (RLS)** untuk pembatasan akses, serta **Supabase Storage** untuk dokumen privat. Arsitektur ini diarahkan untuk memusatkan data organisasi LKS, data pendaftaran, data penerima manfaat, dan dokumen pendukung dalam satu sumber data yang dapat dikelola secara terkontrol.

---

### 1. Arsitektur Backend

Aplikasi menggunakan **Next.js 16**, **React 19**, **TypeScript**, dan **Supabase JavaScript/SSR**. Paket `@supabase/ssr` digunakan untuk integrasi sesi pada sisi server, sedangkan `@supabase/supabase-js` menyediakan akses layanan Supabase. Pemisahan *client* dan *server* tampak pada `src/lib/supabase/client.ts` dan `src/lib/supabase/server.ts`.

| Lapisan | Komponen pada Kode | Tanggung Jawab |
| :--- | :--- | :--- |
| **Frontend** | Next.js App Router, React, TypeScript | Halaman *login*, *dashboard*, formulir, visualisasi, dan interaksi. |
| **Session / Auth** | Supabase Auth, `@supabase/ssr`, `proxy.ts` | *Login* email/password, pembacaan *user*, pemeliharaan *cookie* sesi, dan proteksi *route*. |
| **Database** | Supabase PostgreSQL | Profil, identitas LKS, data sektoral, status pengajuan, dan metadata dokumen. |
| **Authorization** | RLS dan fungsi SQL | Membatasi operasi berdasarkan identitas, *role*, dan kepemilikan LKS. |
| **Object Storage** | Bucket privat `lks-documents` | Menyimpan berkas unggahan dan melayani akses dokumen yang diizinkan. |

---

### 2. Model Data Relasional

Skema membentuk domain data SI-INUK melalui tabel inti dan tabel anak. Tabel `profiles` terhubung ke `auth.users`. Tabel `lks` menjadi entitas induk yang memiliki `slug`, nama LKS, status, wilayah administratif, alamat, koordinat, email, telepon, `created_by`, dan *timestamp*. Relasi ke tabel sektoral menggunakan `lks_id`.

| Kelompok Data | Tabel Utama | Fungsi |
| :--- | :--- | :--- |
| **Identitas & Akun** | `profiles`, `lks` | Profil pengguna dan data induk LKS. |
| **Status & Snapshot** | `lks_registration_snapshot`, `lks_status_history` | Menyimpan *payload* per bagian dan jejak perubahan status. |
| **Legalitas & SDM** | `lks_legalitas`, `lks_sdm` | Data badan hukum, akta, pengesahan, AD/ART, NPWP, pimpinan, dan berkas SDM. |
| **Layanan** | `lks_layanan` dan `lks_layanan_jenis/sasaran/permasalahan/sistem/wilayah` | Memodelkan layanan dalam tabel induk-anak agar kategori berulang tidak ditumpuk dalam satu kolom. |
| **Penerima Manfaat** | `lks_pm`, `lks_pm_penerima_manfaat`, `lks_pm_pembinaan`, `lks_pm_bantuan` | Data penerima manfaat menurut tahun, pembinaan, dan bantuan. |
| **Sarana & Prasarana** | `lks_sarpras` | Inventaris sarana, status ketersediaan, serta dokumen pendukung. |
| **Pendaftaran** | `lks_tanda_daftar` | Status pengajuan, dokumen persyaratan, catatan verifikasi, dan dokumen TDD. |
| **Referensi Wilayah** | `wilayah` | Referensi kecamatan dan desa. |

Skema juga menggunakan tipe `enum`:
* `app_role` (`admin`, `lks`, `viewer`)
* `lks_workflow_status` (`draft`, `menunggu_verifikasi`, `disetujui`, `ditolak`, `tidak_aktif`)
* `registration_section` (`identitas`, `legalitas`, `sdm`, `layanan`, `pm`, `sarpras`, `tanda_daftar`)

*Constraint*, *foreign key*, *unique index*, *check constraint*, serta indeks pencarian membantu menjaga konsistensi data.

---

### 3. Autentikasi dan Siklus Sesi

Halaman *login* memanggil `signInWithPassword` menggunakan email dan kata sandi. Setelah berhasil, aplikasi mengarahkan pengguna ke halaman tujuan yang telah divalidasi agar tetap berada pada *path* internal. `proxy.ts` membuat *server client* Supabase, membaca *user* melalui `auth.getUser()`, mengarahkan pengguna tanpa sesi ke `/login`, dan mengarahkan *user* yang sudah *login* dari halaman *login* ke *dashboard*. Komponen `LksDashboard` juga memeriksa sesi melalui *server client*.

**Alur Siklus Sesi:**
1. Pengguna membuka *route* aplikasi yang dilindungi.
2. `proxy.ts` memeriksa sesi Supabase; bila tidak ada *user*, permintaan diarahkan ke `/login`.
3. Pengguna mengirim kredensial melalui halaman *login*.
4. Supabase Auth memvalidasi kredensial dan membentuk sesi berbasis *cookie*.
5. Halaman yang memerlukan data memanggil Supabase sesuai konteks *client* atau *server*.
6. *Logout* memanggil `auth.signOut()` dan mengakhiri sesi aplikasi.

---

### 4. Otorisasi dan Row Level Security (RLS)

**RLS** diaktifkan pada tabel-tabel utama. Fungsi SQL seperti `is_admin()`, `is_admin_or_lks()`, `can_access_lks(uuid)`, dan `can_access_lks_storage_path(text)` menjadi basis kebijakan (*policy*). Pada *snapshot* skema, akses admin terhadap LKS dibedakan dari akses akun LKS yang dibatasi dengan `created_by = auth.uid()`. Kebijakan tabel anak menelusuri relasi ke `lks_layanan` atau `lks_pm` sebelum memeriksa akses ke LKS induk.

Desain tersebut lebih kuat daripada sekadar menyembunyikan tombol di antarmuka karena pembatasan dilakukan di sisi *database*. Namun, peran `viewer` sudah didefinisikan dalam *enum*, sementara kebijakan khusus baca untuk `viewer` tidak tampak pada rangkaian kebijakan skema yang ditelaah. Karena itu, peran `viewer` belum dapat dianggap sebagai profil akses baca yang selesai.

---

### 5. Penyimpanan File dan Metadata

Helper `src/app/lks/daftar/_lib/attachments.ts` mengunggah file ke bucket privat `lks-documents`. Pola *path* yang digunakan adalah:

```text
lks_id/section/field/filename
```

Setelah unggahan berhasil, helper melakukan `upsert` metadata ke tabel `lks_documents` yang memuat `lks_id`, `document_type`, `file_name`, `storage_path`, `mime_type`, `file_size`, `metadata`, dan `uploaded_by`. Helper mengembalikan `storage_path` agar halaman formulir dapat mengaitkan dokumen dengan *record* sektoral.

Untuk kompatibilitas fitur lama, helper juga mempertahankan *cache* nama file di `localStorage` dan *cache* `Blob` di `IndexedDB`. Artinya, sumber dokumen utama ditujukan ke **Supabase Storage**, sedangkan peramban menyimpan salinan bantu untuk *preview* atau ekspor arsip lokal. *Dashboard* LKS mengambil *signed URL* berdurasi terbatas untuk dokumen **Tanda Daftar Dinas** yang diterbitkan.

---

### Kesimpulan

Fondasi *backend* **SI-INUK** sudah memperlihatkan pola aplikasi data yang terstruktur: **PostgreSQL relasional**, **autentikasi terpusat**, **kebijakan RLS**, dan **object storage privat**. Prioritas berikutnya bukan mengganti fondasi tersebut, melainkan menutup kesenjangan antara skema, dokumentasi, model penugasan pengguna, dan prosedur operasional produksi.

---

Kembali ke [[notes/index|Digital Notes]], baca studi kasus utama [[craft/si-inuk|SI-INUK]], atau jelajahi [[knowledge-graph|Knowledge Graph]].
