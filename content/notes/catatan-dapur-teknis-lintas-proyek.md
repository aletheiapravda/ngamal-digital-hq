---
title: "Catatan Dapur Teknis: Otomatisasi Indeks, PWA, Keamanan Spasial, dan Hak Akses Lintas Proyek"
date: 2026-12-03
tags:
  - budding
  - digital-notes
  - engineering
  - tutorial
  - govtech
---

> **Status Catatan:** 🌿 *Budding* — Arsip resep teknis dari balik layar pengembangan **Ngamal's Digital Garden**, **Team-Hub**, **PIN DINSOSP3A**, dan **SI-INUK**.

Di balik antarmuka aplikasi yang terlihat sederhana bagi pengguna, selalu ada potongan-potongan logika kecil yang menjadi penentu apakah sebuah sistem berjalan mulus atau justru tersendat. Catatan ini merangkum **empat potongan kode kunci** yang paling berkesan selama saya membangun ekosistem digital dari nol—bukan sebagai manual pemrograman yang kaku, melainkan sebagai buku saku (*cheat sheet*) praktis yang dapat dipakai ulang pada proyek berikutnya.

---

### 1. Otomatisasi Indeks & Status Catatan — [[craft/membangun-taman-digital|Ngamal's Digital Garden]]
**Masalah yang Dihadapi:**  
Seiring bertambahnya catatan di dalam taman digital berbasis **Quartz v5**, memperbarui label status pertumbuhan catatan (*Seedling*, *Budding*, *Evergreen*) di seluruh halaman daftar indeks secara manual sangat rawan terlewat.

**Solusi Kode (`sync_index.py`):**  
Skrip Python ringan ini membaca metadata `tags` di setiap berkas Markdown, mencocokkan status terbarunya, dan menyelaraskan seluruh daftar indeks secara otomatis sebelum kode dikirim ke GitHub.

```python
import glob, os, re

STATUS_MAP = {
    "evergreen": "🌳 *Evergreen*",
    "budding": "🌿 *Budding*",
    "seedling": "🌱 *Seedling*",
}

def detect_status(md_text: str) -> str:
    for tag, badge in STATUS_MAP.items():
        if re.search(rf"^\s*-\s*{tag}\b", md_text, re.MULTILINE):
            return badge
    return "🌱 *Seedling*"
```

**Hasilnya:** Cukup mengubah satu tag di dalam artikel, seluruh halaman indeks di taman digital langsung ikut terbarui tanpa perlu menyunting banyak berkas sekaligus.

---

### 2. Mengubah Web Menjadi Aplikasi Instalasi Mandiri (PWA) — [[craft/team-hub-01-overview|Team-Hub v1.0]]
**Masalah yang Dihadapi:**  
Rekan kerja di lapangan membutuhkan akses cepat ke ruang kerja **Team-Hub** dari layar utama ponsel maupun laptop tanpa harus selalu mengetik alamat URL panjang di peramban.

**Solusi Kode (`public/manifest.json` & Registrasi *Service Worker*):**  
Dengan menambahkan berkas manifes standar *Progressive Web App* (PWA) dan mendaftarkan *Service Worker*, aplikasi web dapat diinstal langsung seperti aplikasi *native*.

```json
{
  "name": "Team-Hub Workspace",
  "short_name": "Team-Hub",
  "start_url": "/",
  "display": "standalone",
  "background_color": "#ffffff",
  "theme_color": "#0f172a",
  "icons": [
    { "src": "/icon-192.png", "sizes": "192x192", "type": "image/png" },
    { "src": "/icon-512.png", "sizes": "512x512", "type": "image/png" }
  ]
}
```

**Hasilnya:** Anggota tim dapat memasang ikon **Team-Hub** langsung di *home screen* perangkat masing-masing dengan tampilan layar penuh yang bersih.

---

### 3. Keamanan Data Spasial Publik vs. Admin — [[craft/pin-dinsosp3a-progres-50|PIN DINSOSP3A]]
**Masalah yang Dihadapi:**  
Peta informasi publik harus dapat dilihat secara terbuka oleh masyarakat dan pimpinan tanpa perlu login, tetapi tidak boleh sembarang orang bisa mengubah atau menambahkan titik koordinat kegiatan di basis data **Supabase**.

**Solusi Kode (*Row Level Security* PostgreSQL / Supabase):**  
Menerapkan dua kebijakan *Row Level Security* (RLS) pada tabel `lokasi_kegiatan` untuk memisahkan izin baca publik (`SELECT`) dan hak kelola admin terautentikasi (`authenticated`).

```sql
-- 1. Publik bebas membaca titik peta tanpa login
CREATE POLICY "Publik dapat membaca lokasi kegiatan"
ON public.lokasi_kegiatan
FOR SELECT
USING (true);

-- 2. Hanya admin yang sudah login dapat menambah/mengelola data
CREATE POLICY "Admin login dapat kelola lokasi kegiatan"
ON public.lokasi_kegiatan
FOR ALL
TO authenticated
USING (true)
WITH CHECK (true);
```

**Hasilnya:** Data spasial tetap aman dari manipulasi luar sekaligus selalu terbuka untuk transparansi informasi publik.

---

### 4. Pemisahan Hak Akses Lintas Peran — [[craft/si-inuk|SI-INUK]]
**Masalah yang Dihadapi:**  
Dalam pendataan unsur **PSKS** dan **Lembaga Kesejahteraan Sosial (LKS)**, pengurus lembaga hanya boleh menyunting profil lembaganya sendiri, sedangkan administrator dinas perlu memantau dan memverifikasi data lintas kecamatan.

**Solusi Kode (Pemeriksaan Peran Pengguna & Pemilik Data):**  
Menggabungkan pengecekan metadata peran (`role`) pada sesi autentikasi pengguna dengan validasi kepemilikan baris data (*user ID*).

```javascript
// Menentukan peran pengguna saat sesi login aktif
const userRole = session?.user?.app_metadata?.role || "lks_member";
const isAdmin = userRole === "admin";

// Mengambil data sesuai hak akses peran
const query = supabase.from("profil_lks").select("*");
const { data, error } = isAdmin
  ? await query
  : await query.eq("user_id", session.user.id);
```

**Hasilnya:** Alur pemutakhiran data menjadi tertib—mitra LKS leluasa memperbarui profil lembaganya secara mandiri tanpa risiko melihat atau mengubah data lembaga lain.

---

Kembali ke [[notes/index|Digital Notes]] atau jelajahi keterkaitannya di [[knowledge-graph|Knowledge Graph]].
