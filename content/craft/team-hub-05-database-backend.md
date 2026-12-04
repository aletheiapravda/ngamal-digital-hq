---
title: "Database & Backend Engineering: Fondasi Data di Balik Team-Hub"
date: 2026-12-04
tags:
  - evergreen
  - craft
  - supabase
  - postgresql
  - security
---

> **Seri Dokumentasi Team-Hub (Bagian 5 dari 7 — *Database & Backend Engineering*)**  
> **Status Proyek:** 🌳 *Evergreen* — Siap Produksi  
> **Bagian Sebelumnya:** [[craft/team-hub-04-core-features|Bagian 4: Core Features & Implementation]]

Aplikasi kolaborasi menyimpan lebih dari sekadar teks. Ia mengelola identitas pengguna, relasi kelompok, tugas, pesan, agenda, dokumen, revisi, dan lampiran. Karena itu, *database* dan *backend* memegang peran penting dalam menjaga konsistensi serta membatasi akses terhadap informasi.

**Team-Hub** menggunakan **Supabase** sebagai *backend* terkelola dengan **PostgreSQL**, **Authentication**, **Row Level Security**, **Realtime**, dan **Storage**.

---

### 1. Konfigurasi Supabase Client

Aplikasi membuat satu Supabase *client* melalui `src/lib/supabase.ts`, dengan kredensial yang dibaca dari *environment variables* Vite.

```typescript
import { createClient } from '@supabase/supabase-js'

const supabaseUrl = import.meta.env.VITE_SUPABASE_URL
const supabaseAnonKey = import.meta.env.VITE_SUPABASE_ANON_KEY

if (!supabaseUrl || !supabaseAnonKey) {
  throw new Error('Supabase URL atau Anon Key belum diatur di file .env!')
}

export const supabase = createClient(supabaseUrl, supabaseAnonKey)
```

*Environment variables* yang digunakan adalah `VITE_SUPABASE_URL` dan `VITE_SUPABASE_ANON_KEY`. Karena variabel Vite yang diawali `VITE_` dapat diakses dari *browser*, hanya nilai yang memang aman untuk publik yang boleh diletakkan di sana. *Service-role key* harus tetap berada di lingkungan server yang terlindungi.

---

### 2. Autentikasi dan Profil

**Supabase Auth** menangani registrasi dan *login*. Metadata registrasi memuat nama lengkap, `role`, dan `leader_id` untuk **Member**. Kode aplikasi juga menggunakan profil yang memiliki atribut `id`, `full_name`, `status`, `avatar_url`, `role`, dan `leader_id`.

| Entitas / Konsep | Atribut yang Terlihat pada Kode | Kegunaan |
| :--- | :--- | :--- |
| **Auth User** | `id`, `email`, `metadata` | Identitas autentikasi. |
| **Profile** | `id`, `full_name`, `status`, `avatar_url`, `role`, `leader_id` | Informasi profil dan relasi *Leader–Member*. |
| **Workspace** | `workspace_id` / relasi *workspace* pada data | Konteks kelompok kerja. |

> *Catatan: Tabel di atas merupakan ringkasan atribut yang terlihat pada kode, bukan skema database lengkap. Struktur kolom, constraint, foreign key, dan indeks harus diverifikasi pada definisi database atau migrasi SQL.*

---

### 3. Domain Data Utama

| Tabel yang Dirujuk | Fungsi yang Dapat Disimpulkan dari Kode |
| :--- | :--- |
| **`profiles`** | Menyediakan informasi profil dan daftar pengguna berdasarkan *role*. |
| **`channels`** | Menyimpan kanal komunikasi yang terkait *workspace*. |
| **`messages`** | Menyimpan pesan, pengirim, kanal, grup, lampiran, dan `read_by`. |
| **`tasks`** | Menyimpan penugasan, status, tenggat, target, pelaksana, dan file. |
| **`events`** | Menyimpan agenda, waktu, tipe rapat, lokasi, dan `meeting_room_id`. |
| **`documents`** | Menyimpan dokumen/notulensi dalam *workspace*. |
| **`document_revisions`** | Menyimpan *snapshot* revisi dokumen. |

---

### 4. Relasi Leader, Member, dan Workspace

Kode menghitung `activeLeaderId` berdasarkan `role` profil: **Leader** menggunakan ID akun sendiri, sedangkan **Member** menggunakan `leader_id` dari profil. Nilai ini digunakan sebagai konteks untuk memuat tugas, *event*, dan kanal yang sesuai, sehingga memperlihatkan hubungan logis antara anggota dengan kelompok Leader.

> **Penting:** Logika pemilihan data pada *frontend* bukan kontrol keamanan yang memadai. Kebijakan **Row Level Security (RLS)** harus memastikan pengguna hanya dapat membaca atau mengubah baris yang memang menjadi haknya.

---

### 5. Data Tugas dan Siklus Review

Tipe `Task` pada kode mencakup `id`, `workspace_id`, `title`, `description`, `due_date`, `reference_link`, `status`, `created_at`, `updated_at`, `completed_at`, `completed_by`, `review_status`, `review_note`, `created_by`, `target_type`, `assignee_id`, `instruction_file_url`, `instruction_file_name`, `submission_file_url`, dan `submission_file_name`.

| Kelompok Data | Contoh Atribut |
| :--- | :--- |
| **Identitas & Konteks** | `id`, `workspace_id`, `created_by` |
| **Isi Tugas** | `title`, `description`, `reference_link` |
| **Penjadwalan** | `due_date`, `created_at`, `updated_at` |
| **Status** | `status`: `todo` / `in_progress` / `done` |
| **Review** | `completed_by`, `completed_at`, `review_status`, `review_note` |
| **Penugasan** | `target_type`, `assignee_id` |
| **Lampiran** | `instruction_file_url`, `submission_file_url`, nama file terkait |

```sql
ALTER TABLE public.tasks
ADD COLUMN IF NOT EXISTS due_date timestamptz;
```

---

### 6. Pesan dan Read Receipts

Tipe `TeamMessage` memuat `id`, `channel_id`, `sender_id`, `content`, `created_at`, `read_by`, dan metadata lampiran. Fitur centang baca membutuhkan kolom `read_by` bertipe `uuid[]` pada tabel `public.messages`:

```sql
ALTER TABLE public.messages
ADD COLUMN IF NOT EXISTS read_by uuid[] NOT NULL DEFAULT '{}';
```

Kebijakan RLS harus mengizinkan anggota *workspace* membaca dan memperbarui tanda baca pesan pada kanal *workspace* mereka, dengan pembatasan yang tepat agar pengguna tidak dapat memanipulasi pesan atau *read receipt* di luar ruang lingkupnya.

---

### 7. Storage dan Pengelolaan Lampiran

Kode menggunakan bucket `task-files` untuk unggahan instruksi tugas, hasil pengerjaan, dan lampiran pesan. Setelah file diunggah, aplikasi mengambil *public URL* melalui `getPublicUrl` dan menyimpan referensinya pada baris terkait.

```typescript
const { error } = await supabase.storage
  .from('task-files')
  .upload(path, file, { contentType: file.type || undefined })

if (error) {
  showError(`File gagal diunggah: ${error.message}`)
  return
}

const publicUrl = supabase.storage
  .from('task-files')
  .getPublicUrl(path).data.publicUrl
```

Karena `getPublicUrl` digunakan, akses file bergantung pada konfigurasi bucket publik. Untuk dokumen internal, pertimbangkan bucket privat dan *signed URL* dengan masa berlaku terbatas, serta aturan Storage yang memeriksa identitas dan keanggotaan *workspace*.

---

### 8. Realtime dan Presence

**Supabase Realtime** menyediakan mekanisme untuk menerima perubahan data. Dalam implementasi, *Presence channel* digunakan untuk melacak pengguna yang hadir dan status mengetik. Fitur sinkronisasi pesan, status *online*, dan tanda baca perlu diuji sebagai alur terpisah agar tidak terjadi asumsi bahwa seluruhnya dikendalikan oleh mekanisme yang sama.

---

### 9. Keamanan Backend: Checklist

* Aktifkan **RLS** pada tabel yang berisi data *workspace* dan pengguna.
* Tulis kebijakan `SELECT`, `INSERT`, `UPDATE`, dan `DELETE` sesuai `role` serta keanggotaan *workspace*.
* Pastikan **Member** tidak dapat mengubah tugas atau dokumen milik kelompok lain.
* Pastikan **Leader** hanya mengelola data dalam ruang lingkup *workspace* yang menjadi tanggung jawabnya.
* Audit bucket **Storage**; gunakan akses privat untuk file yang tidak ditujukan untuk publik.
* Jangan pernah mengekspos *service-role key* pada *frontend* atau repositori publik.
* Validasi input dan file di sisi *server/backend*, bukan hanya melalui komponen UI.
* Uji kebijakan dengan akun **Leader** dan **Member** yang berbeda, termasuk skenario akses lintas *workspace*.

---

### Penutup

*Database* dan *backend* adalah lapisan yang menjaga agar kolaborasi tetap tertib ketika jumlah pengguna dan aktivitas bertambah. Supabase menyediakan komponen penting, tetapi kualitas sistem tetap bergantung pada rancangan relasi, validasi data, kebijakan akses, pengelolaan file, dan pengujian. Fondasi tersebut perlu diperlakukan sebagai bagian inti produk, bukan sekadar konfigurasi pendukung.

---

**Navigasi Seri Team-Hub:** [[craft/team-hub-04-core-features|← Bagian 4: Core Features & Implementation]] · **Bagian 5: Database & Backend Engineering** *(Saat Ini)* · [[craft/team-hub-06-technical-review-blueprint|Bagian 6: Technical Review & Future Blueprint →]]  
Kembali ke [[craft/index|Project Showcase]] atau telusuri keterkaitannya di [[knowledge-graph|Knowledge Graph]].
