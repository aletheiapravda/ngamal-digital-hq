---
title: "Development Journey: Dari Fondasi Kode Menuju Workspace Kolaboratif"
date: 2026-12-04
tags:
  - evergreen
  - craft
  - engineering
  - supabase
  - react
---

> **Seri Dokumentasi Team-Hub (Bagian 3 dari 7 — *Development Journey*)**  
> **Status Proyek:** 🌳 *Evergreen* — Siap Produksi  
> **Bagian Sebelumnya:** [[craft/team-hub-02-system-architecture|Bagian 2: System Architecture]]

Perjalanan pengembangan **Team-Hub** dapat dibaca sebagai proses menerjemahkan kebutuhan koordinasi menjadi kemampuan perangkat lunak. Dimulai dari fondasi aplikasi web, pengembangan bergerak ke identitas pengguna, *dashboard*, tugas, komunikasi, rapat, dokumentasi, lalu kesiapan aplikasi untuk dijalankan dan dipublikasikan.

---

### 1. Tahap Fondasi: Menyiapkan Lingkungan

Proyek menggunakan **React**, **TypeScript**, dan **Vite**. Struktur awal memisahkan file publik, kode sumber, konfigurasi, dan *library* koneksi *backend*. Dependensi dipasang melalui `npm` dan aplikasi dijalankan pada *development server*.

**Perintah awal:**

```bash
npm install
npm run dev
```

Pada tahap ini, pengembang memastikan proyek dapat dijalankan, konfigurasi TypeScript dan Vite tersedia, serta dependensi utama berhasil dipasang.

---

### 2. Tahap Koneksi Backend

Setelah fondasi *frontend* tersedia, aplikasi dihubungkan dengan **Supabase**. File `src/lib/supabase.ts` membaca URL proyek dan *anon key* dari *environment variables*, lalu membuat *client* yang digunakan bagian aplikasi.

**Contoh inisialisasi:**

```typescript
import { createClient } from '@supabase/supabase-js'

const supabaseUrl = import.meta.env.VITE_SUPABASE_URL
const supabaseAnonKey = import.meta.env.VITE_SUPABASE_ANON_KEY

if (!supabaseUrl || !supabaseAnonKey) {
  throw new Error('Supabase URL atau Anon Key belum diatur di file .env!')
}

export const supabase = createClient(supabaseUrl, supabaseAnonKey)
```

---

### 3. Tahap Identitas: Leader dan Member

Sistem autentikasi menyediakan registrasi dan *login*. Saat registrasi, metadata menyimpan nama lengkap, peran (`role`), dan `leader_id` untuk pengguna dengan peran **Member**. Relasi tersebut menjadi dasar konteks kelompok dalam aplikasi.

**Contoh alur autentikasi dari `App.tsx`:**

```typescript
const result = isSignUp
  ? await supabase.auth.signUp({
      email,
      password,
      options: {
        data: {
          full_name: fullName.trim() || email.split('@')[0] || 'Pengguna',
          role: signupRole,
          leader_id: signupRole === 'member' ? signupLeaderId : null,
        },
      },
    })
  : await supabase.auth.signInWithPassword({ email, password })

if (result.error) setAuthError(result.error.message)
```

---

### 4. Tahap Dashboard dan Pengelolaan Pekerjaan

*Dashboard* menyajikan ringkasan tugas, agenda, dan anggota. Setelah itu, manajemen tugas menyediakan penugasan tim maupun personal, deskripsi, tautan referensi, *due date*, serta lampiran. Status tugas menggunakan `todo`, `in_progress`, dan `done`. Data tugas dikaitkan dengan *workspace* dan pengguna pembuat.

**Contoh penyimpanan tugas (ringkasan pola dari `App.tsx`):**

```typescript
const { data, error } = await supabase
  .from('tasks')
  .insert({
    workspace_id: workspace.id,
    title: newTaskTitle.trim(),
    description: newTaskDescription.trim() || null,
    due_date: newTaskDueDate
      ? new Date(newTaskDueDate).toISOString()
      : null,
    status: 'todo',
    created_by: session.user.id,
    target_type: taskTargetType,
    assignee_id: taskTargetType === 'personal' ? taskAssigneeId : null,
  })
  .select()
  .single()
```

---

### 5. Tahap Komunikasi

**Team Messenger** mengirim pesan ke tabel `messages`. Lampiran pesan diunggah ke Storage dan metadata file dikaitkan ke pesan. *Presence* digunakan untuk menampilkan anggota *online* dan status mengetik.

**Contoh pengiriman pesan:**

```typescript
const { error } = await supabase.from('messages').insert({
  channel_id: activeChannel.id,
  sender_id: session.user.id,
  leader_group_id: activeLeaderId,
  content,
})

if (error) {
  showError(`Pesan tidak terkirim: ${error.message}`)
}
```

---

### 6. Tahap Agenda dan Rapat

Kalender mengelola rapat *online* dan *offline*. Rapat *online* menggunakan **Jitsi Meet**. Untuk rapat *offline*, *event* dapat menyimpan lokasi atau tempat. Tahap ini memperluas aplikasi dari pengelolaan tugas menjadi koordinasi waktu dan pertemuan.

**Contoh fungsi URL Jitsi:**

```typescript
function getMeetingLink(event: TeamEvent) {
  const room = event.meeting_room_id || event.id
  return `https://jit.si{encodeURIComponent(room)}`
}
```

---

### 7. Tahap Notulensi dan Arsip

Editor notulensi menyimpan data dokumen dan membuat *snapshot* pada `document_revisions`. Riwayat dapat diambil berdasarkan `document_id` dan diurutkan dari revisi terbaru. Pusat *History* juga menggabungkan tugas selesai dan riwayat rapat untuk kebutuhan arsip.

**Contoh *query* revisi:**

```typescript
const { data, error } = await supabase
  .from('document_revisions')
  .select('*')
  .eq('document_id', selectedDocumentId)
  .order('created_at', { ascending: false })
```

---

### 8. Tahap Responsivitas dan PWA

Antarmuka responsif untuk *smartphone* dan *desktop* serta dukungan *Progressive Web App* (PWA). `vite.config.ts` memuat konfigurasi manifes dan `autoUpdate` untuk menyediakan pengalaman yang fleksibel lintas perangkat.

---

### 9. Tahap Build dan Persiapan Publikasi

`package.json` mendefinisikan *script* `dev`, `build`, `lint`, dan `preview`. Proses *build* menjalankan pemeriksaan TypeScript melalui `tsc -b` sebelum Vite menghasilkan aset distribusi.

**Script proyek (`package.json`):**

```json
{
  "scripts": {
    "dev": "vite",
    "build": "tsc -b && vite build",
    "lint": "eslint .",
    "preview": "vite preview"
  }
}
```

Konfigurasi *environment* lokal menggunakan `VITE_SUPABASE_URL` dan `VITE_SUPABASE_ANON_KEY`, dengan alur *deployment* melalui **Cloudflare Pages** dan CI/CD otomatis dari GitHub.

---

### Apa yang Dipelajari dari Iterasi?

Perbandingan antariterasi memperlihatkan bahwa dokumentasi proyek berkembang dari singkat pada versi awal menjadi deskripsi fitur dan panduan operasional yang lebih lengkap pada tahap berikutnya. Berkas `App.tsx` terbaru berukuran besar, sekitar 235 ribu karakter, sehingga pemisahan komponen dan layanan menjadi peluang perbaikan struktural untuk tahap berikutnya.

> **Kesimpulan Perjalanan:** Pengembangan Team-Hub bergerak dari fondasi aplikasi menuju rangkaian proses kerja yang saling berhubungan. Tahap selanjutnya bukan hanya menambah fitur, tetapi memperkuat struktur kode, keamanan, pengujian, dan dokumentasi operasional.

---

**Navigasi Seri Team-Hub:** [[craft/team-hub-02-system-architecture|← Bagian 2: System Architecture]] · **Bagian 3: Development Journey** *(Saat Ini)* · [[craft/team-hub-04-core-features|Bagian 4: Core Features & Implementation →]]  
Kembali ke [[craft/index|Project Showcase]] atau telusuri keterkaitannya di [[knowledge-graph|Knowledge Graph]].
