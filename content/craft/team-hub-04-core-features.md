---
title: "Core Features & Implementation: Fitur yang Menggerakkan Team-Hub"
date: 2026-12-04
tags:
  - evergreen
  - craft
  - typescript
  - supabase
  - features
---

> **Seri Dokumentasi Team-Hub (Bagian 4 dari 7 — *Core Features & Implementation*)**  
> **Status Proyek:** 🌳 *Evergreen* — Siap Produksi  
> **Bagian Sebelumnya:** [[craft/team-hub-03-development-journey|Bagian 3: Development Journey]]

Kekuatan sebuah *workspace* kolaboratif tidak ditentukan oleh banyaknya menu, melainkan oleh seberapa baik fitur-fitur itu mendukung alur kerja nyata. **Team-Hub** menggabungkan ringkasan aktivitas, manajemen tugas, komunikasi, agenda rapat, notulensi, dan arsip. Artikel ini membahas fitur utama beserta contoh kode yang relevan dari implementasi.

---

### 1. Overview Dashboard

*Dashboard* memberikan ringkasan kondisi *workspace*, mencakup statistik tugas aktif dan selesai, agenda rapat terdekat, serta pemantauan anggota tim binaan. Dengan ringkasan tersebut, pengguna dapat memperoleh konteks awal sebelum masuk ke modul tertentu.

---

### 2. Registrasi dan Login

Autentikasi menggunakan **Supabase Auth**. Pada registrasi, metadata menyimpan `full_name`, `role`, dan `leader_id` untuk **Member**. Pada *login*, aplikasi menggunakan *email* dan *password*.

**Contoh Kode 1 — Auth:**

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

Kode tersebut memperlihatkan perbedaan proses registrasi dan *login*. Metadata membantu menghubungkan profil ke konteks peran, sedangkan kontrol akses data harus tetap ditangani *backend*.

---

### 3. Task Management dan Delegasi

Tugas dapat diarahkan kepada seluruh tim atau anggota tertentu. Data tugas mencakup judul, deskripsi, *due date*, tautan referensi, status, pembuat, *target type*, dan *assignee*. File instruksi dan hasil pekerjaan dapat dikaitkan melalui **Supabase Storage**.

**Contoh Kode 2 — Membuat Tugas:**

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
    reference_link: newTaskReferenceLink.trim() || null,
    status: 'todo',
    created_by: session.user.id,
    target_type: taskTargetType,
    assignee_id: taskTargetType === 'personal' ? taskAssigneeId : null,
  })
  .select()
  .single()
```

| Status Data | Makna |
| :--- | :--- |
| **`todo`** | Tugas belum mulai dikerjakan. |
| **`in_progress`** | Tugas sedang dikerjakan. |
| **`done`** | Tugas ditandai selesai. |

Tipe `Task` dalam kode juga memuat `review_status` dengan nilai `pending`, `revision`, atau `well_done`. Ini memungkinkan pemisahan antara status pengerjaan dan status peninjauan hasil.

---

### 4. Team Messenger

Pesan disimpan pada tabel `messages` dengan `channel_id`, `sender_id`, `leader_group_id`, dan `content`.

**Contoh Kode 3 — Mengirim Pesan:**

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

*Presence* digunakan untuk status anggota *online* dan indikator mengetik. Contoh berikut berlangganan perubahan *Presence* pada kanal *workspace*.

**Contoh Kode 4 — Presence:**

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

### 5. Lampiran Tugas dan Pesan

Bucket `task-files` digunakan untuk menyimpan file. Setelah *upload*, kode mengambil *public URL* dan mengaitkannya dengan data tugas atau pesan. Penggunaan *public URL* perlu disesuaikan dengan klasifikasi dokumen.

**Contoh Kode 5 — Upload File:**

```typescript
const { error: uploadError } = await supabase.storage
  .from('task-files')
  .upload(path, file, { contentType: file.type || undefined })

if (uploadError) {
  showError(`File gagal diunggah: ${uploadError.message}`)
  return
}

const fileUrl = supabase.storage
  .from('task-files')
  .getPublicUrl(path).data.publicUrl
```

---

### 6. Kalender dan Jitsi Meet

Agenda dapat berupa rapat *online* maupun *offline*. Fungsi `getMeetingLink` memilih `meeting_room_id` atau ID *event* sebagai identitas ruang, kemudian membentuk tautan **Jitsi Meet**.

**Contoh Kode 6 — Tautan Jitsi:**

```typescript
function getMeetingLink(event: TeamEvent) {
  const room = event.meeting_room_id || event.id
  return `https://jit.si{encodeURIComponent(room)}`
}
```

---

### 7. Notulensi dan Version History

Setiap penyimpanan dokumen dapat membuat *snapshot* baru pada `document_revisions`. Riwayat ditampilkan dari revisi terbaru, dan fitur pratinjau serta *restore* membantu menjaga akuntabilitas perubahan.

**Contoh Kode 7 — Mengambil Revisi:**

```typescript
const { data, error } = await supabase
  .from('document_revisions')
  .select('*')
  .eq('document_id', selectedDocumentId)
  .order('created_at', { ascending: false })
```

---

### 8. History dan Ekspor CSV

Pusat *History* menggabungkan data tugas selesai dan agenda rapat. Fungsi `csvCell` melakukan *escaping* tanda kutip dan menambahkan apostrof jika nilai diawali karakter yang berpotensi ditafsirkan *spreadsheet* sebagai formula (*CSV Injection protection*).

**Contoh Kode 8 — Pengamanan Nilai CSV:**

```typescript
function csvCell(value: string | null | undefined) {
  const text = value ?? ''
  const safeText = /^[\s]*[=+\-@]/.test(text) ? `'${text}` : text
  return `"${safeText.replace(/"/g, '""')}"`
}
```

Setelah baris data disusun, aplikasi membuat `Blob` bertipe `text/csv`, membuat *object URL*, lalu memicu unduhan file dengan nama laporan. Ini membantu pengguna mengolah arsip di Excel atau WPS Office.

---

### Kesimpulan Implementasi

Rangkaian fitur Team-Hub membentuk alur yang saling terkait: pengguna masuk, melihat ringkasan, menerima atau membuat tugas, berkomunikasi, menghadiri rapat, menyusun notulensi, dan menyimpan riwayat. Contoh kode di atas memperlihatkan pola implementasi yang digunakan, tetapi bukan pengganti dokumentasi skema database, kebijakan akses, maupun pengujian *end-to-end*.

---

**Navigasi Seri Team-Hub:** [[craft/team-hub-03-development-journey|← Bagian 3: Development Journey]] · **Bagian 4: Core Features & Implementation** *(Saat Ini)* · [[craft/team-hub-05-database-backend|Bagian 5: Database & Backend Engineering →]]  
Kembali ke [[craft/index|Project Showcase]] atau telusuri keterkaitannya di [[knowledge-graph|Knowledge Graph]].
