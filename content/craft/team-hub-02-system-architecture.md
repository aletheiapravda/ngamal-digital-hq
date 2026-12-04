---
title: "System Architecture: Bagaimana Komponen Team-Hub Saling Terhubung"
date: 2026-12-04
tags:
  - evergreen
  - craft
  - architecture
  - supabase
  - pwa
---

> **Seri Dokumentasi Team-Hub (Bagian 2 dari 7 — *System Architecture*)**  
> **Status Proyek:** 🌳 *Evergreen* — Siap Produksi  
> **Bagian Sebelumnya:** [[craft/team-hub-01-overview|Bagian 1: Project Overview Team-Hub]]

Arsitektur **Team-Hub** dapat dipahami sebagai aplikasi web dengan *frontend* **React** dan **TypeScript** yang berkomunikasi dengan layanan *backend* **Supabase**. Lapisan antarmuka menangani tampilan dan interaksi pengguna, sedangkan Supabase menyediakan autentikasi, database **PostgreSQL**, kebijakan akses, *realtime*, dan penyimpanan file. Integrasi **Jitsi Meet** digunakan untuk ruang konferensi video.

> **Prinsip Arsitektur:** *Frontend* mengelola pengalaman pengguna; *backend* mengelola identitas, data, dan akses. Pemisahan tanggung jawab ini membantu aplikasi berkembang tanpa menjadikan antarmuka sebagai satu-satunya penjaga keamanan.

---

### Peta Lapisan Sistem

| Lapisan | Teknologi | Peran |
| :--- | :--- | :--- |
| **Presentation** | React 19, TypeScript, Tailwind CSS, Lucide React | Menyusun halaman *dashboard*, tugas, pesan, kalender, dokumen, dan komponen antarmuka. |
| **Development & Build** | Vite, TypeScript, ESLint | Menjalankan server pengembangan, pemeriksaan tipe, *linting*, dan proses *build*. |
| **Backend Services** | Supabase JavaScript Client | Menghubungkan aplikasi dengan Auth, PostgreSQL, Realtime, dan Storage. |
| **Data** | PostgreSQL | Menyimpan profil, tugas, pesan, agenda, dokumen, serta revisi. |
| **File Services** | Supabase Storage | Menyimpan lampiran dan dokumen yang diunggah. |
| **Video Meeting** | Jitsi Meet | Menyediakan ruang rapat daring melalui tautan *meeting*. |
| **PWA & Hosting** | `vite-plugin-pwa`, Cloudflare Pages | Menyiapkan manifes PWA serta *deployment* dan CI/CD otomatis dari GitHub. |

---

### Aliran Permintaan

1. Pengguna melakukan tindakan pada antarmuka, misalnya membuka tugas atau mengirim pesan.
2. Komponen React mengelola *state* dan memanggil **Supabase JavaScript Client**.
3. Supabase memproses permintaan sesuai autentikasi dan kebijakan akses yang berlaku.
4. PostgreSQL menyimpan atau mengembalikan data; Storage menangani objek file.
5. *Frontend* memperbarui tampilan berdasarkan respons atau pembaruan yang diterima.
6. Untuk rapat daring, aplikasi membentuk tautan ruang **Jitsi Meet** berdasarkan identitas ruang.

---

### Frontend: React, TypeScript, dan Vite

**React** digunakan untuk membangun antarmuka berbasis komponen. **TypeScript** menyediakan tipe bagi data dan fungsi sehingga struktur objek seperti profil, pesan, tugas, dan agenda dapat dinyatakan secara lebih eksplisit. **Vite** menjadi *tooling* pengembangan dan *build*. **Tailwind CSS** digunakan sebagai pendekatan *styling*, sementara **Lucide React** menyediakan ikon.

**Contoh konfigurasi `package.json` (ringkasan dependensi):**

```json
{
  "dependencies": {
    "@supabase/supabase-js": "^2.119.2",
    "lucide-react": "^1.81.0",
    "react": "^19.3.1",
    "react-dom": "^19.3.1"
  },
  "devDependencies": {
    "@tailwindcss/vite": "^4.3.5",
    "typescript": "~6.0.3",
    "vite": "^8.4.0",
    "vite-plugin-pwa": "^2.0.0"
  }
}
```

> *Catatan: Versi di atas merupakan deklarasi dalam `package.json` arsip yang diperiksa. Versi terpasang aktual dapat dipastikan melalui `package-lock.json` saat instalasi.*

---

### Backend: Supabase

**Supabase** menjadi titik integrasi utama antara *frontend* dan layanan *backend*. Proyek menggunakan **Supabase Auth** untuk identitas, **PostgreSQL** untuk data relasional, **Row Level Security** untuk membatasi akses baris, **Realtime** untuk pembaruan tertentu, dan **Storage** untuk file.

**Contoh kode — `src/lib/supabase.ts`:**

```typescript
import { createClient } from '@supabase/supabase-js'

const supabaseUrl = import.meta.env.VITE_SUPABASE_URL
const supabaseAnonKey = import.meta.env.VITE_SUPABASE_ANON_KEY

if (!supabaseUrl || !supabaseAnonKey) {
  throw new Error('Supabase URL atau Anon Key belum diatur di file .env!')
}

export const supabase = createClient(supabaseUrl, supabaseAnonKey)
```

Koneksi dibuat satu kali dan diekspor untuk digunakan oleh bagian aplikasi lain. Nilai konfigurasi dibaca dari *environment variables* Vite. Kunci yang ditempatkan di *frontend* harus merupakan *anon/publishable key*; *service-role key* tidak boleh diekspos ke *browser*.

---

### Realtime, Presence, dan Sinkronisasi

**Team Messenger** memiliki sinkronisasi *real-time* dan *auto-sync*, status anggota *online*, indikator mengetik, serta centang baca. Dalam kode, **Supabase Presence** digunakan untuk menyinkronkan kehadiran dan status mengetik. Mekanisme pengambilan pesan perlu dipahami terpisah dari Presence; tidak semua pembaruan pesan otomatis berarti seluruh fitur berjalan melalui satu kanal *realtime*.

**Contoh Presence Channel:**

```typescript
const channel = supabase.channel(`team-presence-${workspace.id}`, {
  config: { presence: { key: session.user.id } },
})

channel
  .on('presence', { event: 'sync' }, syncOnlineMembers)
  .on('presence', { event: 'join' }, syncOnlineMembers)
  .on('presence', { event: 'leave' }, syncOnlineMembers)
  .subscribe()
```

---

### Integrasi Jitsi Meet

Aplikasi menggunakan **Jitsi Meet** untuk rapat *online*. Fungsi `getMeetingLink` membentuk URL berdasarkan `meeting_room_id`; jika tidak tersedia, ID *event* digunakan sebagai *fallback*.

**Contoh pembentuk tautan rapat:**

```typescript
function getMeetingLink(event: TeamEvent) {
  const room = event.meeting_room_id || event.id
  return `https://jit.si{encodeURIComponent(room)}`
}
```

---

### Progressive Web App (PWA)

`vite.config.ts` mengaktifkan plugin `VitePWA` dengan `registerType: "autoUpdate"` dan manifes yang mendefinisikan nama aplikasi, mode `standalone`, `start_url`, `scope`, warna tema, serta ikon 192 dan 512 piksel.

**Contoh ringkas konfigurasi PWA:**

```typescript
VitePWA({
  registerType: "autoUpdate",
  manifest: {
    name: "Team-Hub Workspace",
    short_name: "Team-Hub",
    display: "standalone",
    start_url: "/",
    scope: "/",
    icons: [
      {
        src: "/pwa-192x192.png",
        sizes: "192x192",
        type: "image/png",
        purpose: "any maskable"
      },
      {
        src: "/pwa-512x512.png",
        sizes: "512x512",
        type: "image/png",
        purpose: "any maskable"
      }
    ]
  }
})
```

Manifes PWA membantu aplikasi dipasang pada perangkat yang mendukung. Keberadaan manifes tidak dengan sendirinya membuktikan dukungan *offline* penuh; strategi *cache* dan perilaku *offline* perlu diperiksa dan diuji.

---

### Deployment yang Didokumentasikan

Aplikasi menggunakan **Cloudflare Pages** sebagai layanan *deployment* dan *hosting* dengan CI/CD otomatis dari GitHub, serta menyediakan perintah *build* melalui TypeScript dan Vite.

**Perintah utama:**

```bash
npm install
npm run dev
npm run build
```

---

### Ringkasan dan Batasan

Arsitektur Team-Hub menggabungkan antarmuka web modern, layanan *backend* terkelola, database relasional, penyimpanan file, dan konferensi video eksternal. Desain tersebut menyediakan fondasi yang relevan untuk aplikasi kolaborasi. Evaluasi lanjutan sebaiknya berfokus pada kebijakan akses, pemisahan modul kode, strategi sinkronisasi, dan pengujian *deployment*.

---

**Navigasi Seri Team-Hub:** [[craft/team-hub-01-overview|← Bagian 1: Project Overview]] · **Bagian 2: System Architecture** *(Saat Ini)* · [[craft/team-hub-03-development-journey|Bagian 3: Development Journey →]]  
Kembali ke [[craft/index|Project Showcase]] atau telusuri keterkaitannya di [[knowledge-graph|Knowledge Graph]].
