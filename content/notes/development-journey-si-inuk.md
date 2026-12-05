---
title: "Development Journey SI-INUK: Dari Pemetaan Wilayah Menuju Layanan Digital Terpadu"
date: 2026-12-05
tags:
  - evergreen
  - digital-notes
  - engineering
  - nextjs
  - supabase
  - si-inuk
---

> **Catatan Perjalanan Rekayasa (*Development Journey*)** — Kisah di balik layar pembangunan aplikasi **[[craft/si-inuk|SI-INUK]]**, mulai dari merancang skema data relasional, mengamankan sesi *server-side*, hingga membangun tujuh modul pendaftaran mandiri Lembaga Kesejahteraan Sosial (LKS) dan layanan LK3 di Kabupaten Manggarai Barat.

---

### Mengapa Catatan Perjalanan Ini Ditulis?

Membangun sistem informasi untuk pelayanan publik bukan sekadar menyusun antarmuka formulir di layar. Di balik peta sebaran dan dasbor **SI-INUK**, terdapat proses panjang bertahap untuk menerjemahkan aturan administrasi sosial menjadi struktur basis data yang tertib, aman, dan mudah digunakan oleh unsur Potensi dan Sumber Kesejahteraan Sosial (PSKS) maupun staf dinas.

---

### Fase 1: Merapikan Fondasi Data Relasional & Pemetaan Spasial

Pada fase paling awal, tantangan terbesarnya adalah menyatukan format pendataan LKS yang sebelumnya tersebar di lembar kerja manual ke dalam basis data **PostgreSQL (Supabase)** sekaligus menyiapkan peta batas administratif Kabupaten Manggarai Barat (`manggarai-barat.geojson`).

* **Narasi & Pembelajaran:**  
  Awalnya, rancangan tabel sempat terpecah ke dalam beberapa berkas draf skema terpisah. Namun, semakin banyak atribut yang dipetakan, semakin terlihat bahwa menumpuk seluruh data lembaga ke dalam satu tabel besar akan menyulitkan pemeliharaan. Solusinya adalah mengonsolidasikan seluruh struktur ke dalam satu skema relasional tunggal (`supabase/schema.sql`) yang memisahkan entitas induk lembaga (`lks`) dengan tabel-tabel anak sesuai domain layanannya.
* **Sisi Teknis & Potongan Kode:**  
  Penerapan tipe `enum` dan relasi kunci asing (`lks_id`) menjaga agar alur status pengajuan dan bagian formulir tetap konsisten sejak tingkat database:

```sql
-- Konsolidasi tipe status & bagian pendaftaran pada schema.sql
CREATE TYPE app_role AS ENUM ('admin', 'lks', 'viewer');
CREATE TYPE lks_workflow_status AS ENUM (
  'draft',
  'menunggu_verifikasi',
  'disetujui',
  'ditolak',
  'tidak_aktif'
);

CREATE TABLE IF NOT EXISTS public.lks (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  slug text UNIQUE NOT NULL,
  nama_lks text NOT NULL,
  status lks_workflow_status NOT NULL DEFAULT 'draft',
  kecamatan text,
  desa text,
  latitude double precision,
  longitude double precision,
  created_by uuid REFERENCES auth.users(id)
);
```

---

### Fase 2: Pematangan Antarmuka & Perlindungan Sesi di Sisi Server

Setelah fondasi basis data kokoh, fokus pengembangan bergeser ke pintu masuk sistem (*authentication*), kenyamanan antarmuka pengguna, dan perlindungan rute halaman agar data lembaga tidak dapat diakses sembarang pihak.

* **Narasi & Pembelajaran:**  
  Pada aplikasi yang menangani dokumen legalitas dan data penerima manfaat, pemeriksaan sesi pengguna tidak boleh hanya mengandalkan kode di peramban (*client-side*). Validasi sesi perlu dipindahkan ke lapisan *server-side* (`@supabase/ssr` dan `proxy.ts`) sehingga setiap permintaan halaman terlindungi diperiksa langsung di server sebelum konten dirender.
* **Sisi Teknis & Potongan Kode:**  
  Pemisahan klien server (`src/lib/supabase/server.ts`) dan penjagaan rute memastikan pengguna tanpa sesi otomatis diarahkan kembali ke halaman masuk:

```typescript
// src/lib/supabase/server.ts — Membaca sesi pengguna secara aman di sisi server
import { createServerClient } from '@supabase/ssr'
import { cookies } from 'next/headers'

export async function createClient() {
  const cookieStore = await cookies()

  return createServerClient(
    process.env.NEXT_PUBLIC_SUPABASE_URL!,
    process.env.NEXT_PUBLIC_SUPABASE_ANON_KEY!,
    {
      cookies: {
        getAll() {
          return cookieStore.getAll()
        },
        setAll(cookiesToSet) {
          cookiesToSet.forEach(({ name, value, options }) =>
            cookieStore.set(name, value, options)
          )
        },
      },
    }
  )
}
```

---

### Fase 3: Ekspansi Tujuh Modul Pendaftaran Mandiri & Tata Kelola Lampiran

Pada fase ini, alur pendataan LKS dimekarkan menjadi tujuh modul formulir terstruktur yang mencerminkan kelengkapan administrasi lapangan sesungguhnya: **Identitas**, **Legalitas**, **SDM**, **Layanan**, **Penerima Manfaat (`pm`)**, **Sarana & Prasarana (`sarpras`)**, hingga pengajuan **Tanda Daftar Dinas (`tanda-daftar`)**.

* **Narasi & Pembelajaran:**  
  Pengurus LKS di lapangan sering mengisi berkas secara bertahap dan membutuhkan kepastian bahwa dokumen pendukung (seperti akta notaris, AD/ART, atau NPWP) tersimpan aman. Karena itu, dikembangkan jalur unggah terpadu ke bucket privat `lks-documents` yang sekaligus mencatat metadata berkas ke tabel `lks_documents` dan menyediakan *signed URL* berdurasi terbatas saat dokumen Tanda Daftar Dinas diterbitkan.
* **Sisi Teknis & Potongan Kode:**  
  Pola penamaan jalur penyimpanan (`storage_path`) disusun berhierarki per lembaga dan bagian formulir agar tertib saat diaudit:

```typescript
// Pola pengunggahan dokumen privat ke bucket lks-documents
const storagePath = `${lksId}/${section}/${field}/${safeFileName}`

const { error: uploadError } = await supabase.storage
  .from('lks-documents')
  .upload(storagePath, file, { upsert: true })

if (!uploadError) {
  await supabase.from('lks_documents').upsert({
    lks_id: lksId,
    document_type: field,
    file_name: file.name,
    storage_path: storagePath,
    mime_type: file.type,
    file_size: file.size,
  })
}
```

---

### Fase 4: Penyatuan Ekosistem Dasbor, Peta Spasial, & Kesiapan Lapangan

Fase pematangan akhir menyatukan seluruh komponen ke dalam pengalaman kerja yang utuh: **Dasbor Mandiri LKS** (`lks-dashboard.tsx`) bagi pengurus lembaga, **Modul Layanan Pendampingan LK3** (`/lk3/layanan-pendampingan`), serta **Dasbor Utama SI-INUK** (`si-inuk-dashboard.tsx`) lengkap dengan peta spasial interaktif (`psks-map.tsx`) bagi admin DINSOSP3A.

* **Narasi & Pembelajaran:**  
  Di tahap ini, kualitas aplikasi diuji melalui skenario penggunaan nyata—memastikan admin dapat memantau sebaran wilayah dan memverifikasi pengajuan, sementara masing-masing LKS memiliki ruang kerja tersendiri lengkap dengan alur keluar (*logout*) dan pemantauan status yang jelas.
* **Sisi Teknis:**  
  Integrasi `location-picker.tsx` dan `psks-map.tsx` memadukan koordinat titik lokasi lembaga dengan lapisan poligon kecamatan Manggarai Barat sehingga pengambilan keputusan dan pemetaan potensi kesejahteraan sosial dapat dilakukan secara visual.

---

### Tiga Pelajaran Utama dari Perjalanan Pengembangan

1. **Struktur Data Menentukan Kelenturan Fitur:** Memisahkan layanan, jenis sasaran, dan data penerima manfaat ke dalam tabel relasional sejak awal membuat penambahan tujuh modul pendaftaran berjalan mulus tanpa merombak inti sistem.
2. **Keamanan Harus Ditegakkan di Lapisan Server & Database:** Mengombinasikan proteksi sesi server (`@supabase/ssr`), bucket penyimpanan privat, dan kebijakan *Row Level Security* memastikan batas akses antarlembaga terjaga secara nyata.
3. **Dokumentasi Teknis adalah Bagian dari Produk:** Mencatat alur skema, struktur folder, dan keputusan desain membuat sistem ini mudah dirawat dan dikembangkan lebih lanjut oleh tim di masa mendatang.

---

Kembali ke [[notes/index|Digital Notes]], baca [[notes/catatan-database-si-inuk|Catatan Database SI-INUK]], atau lihat studi kasus utama [[craft/si-inuk|SI-INUK]].
