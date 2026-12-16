---
title: "e-logbook: Melawan Lupa"
date: 2026-12-16
tags:
  - evergreen
  - project
  - web-app
  - logbook
  - supabase
  - apps-script
---

Catatan kerja harian sering kali tercecer di berbagai tempat: sebagian terselip di buku catatan fisik, sebagian tertimbun di obrolan pesan instan, dan foto dokumentasi lapangan menumpuk tanpa keterangan di galeri ponsel. Ketika tiba waktunya menyusun laporan bulanan atau melakukan evaluasi bersama pimpinan, mencari kembali bukti kegiatan dan waktu pelaksanaannya sering menguras waktu.

Dari kebutuhan sederhana untuk melawan lupa, merapikan dokumentasi, serta memudahkan pimpinan memverifikasi pekerjaan harian secara langsung melalui tanda tangan elektronik (*e-signature*), lahirlah aplikasi web pribadi **E-Logbook**.

---


> 🔗 **Akses Aplikasi:** [Buka Aplikasi E-Logbook](https://e-logbook.pages.dev/)

<div style="text-align: center; margin: 1.25rem 0;">
  <img src="/assets/dashboard-e-logbook.png" alt="Dashboard Logbook Harian E-Logbook" style="max-width: 640px; width: 100%; height: auto; border-radius: 12px; border: 1px solid rgba(128,128,128,0.25); box-shadow: 0 4px 14px rgba(0,0,0,0.08);" />
  <p style="font-size: 0.85rem; color: var(--gray); margin-top: 0.45rem;"><em>Tampilan antarmuka Dashboard Logbook Harian dengan grafik progres, bukti Google Drive, dan validasi tanda tangan digital.</em></p>
</div>

### Perbedaan Ruang Kerja: E-Logbook vs Team-Hub

Meski sama-sama berangkat dari kebutuhan mencatat dan memantau pekerjaan, **E-Logbook** dan **[[craft/team-hub-01-overview|Team-Hub]]** memiliki cakupan penggunaan yang berbeda dan saling melengkapi:

| Aspek | E-Logbook (Privat) | Team-Hub (Organisasi & Tim) |
| :--- | :--- | :--- |
| **Cakupan Pengguna** | Digunakan secara **privat/personal** oleh satu individu sebagai catatan kerja harian pribadi. | Digunakan secara **kolektif oleh organisasi, tim, atau kelompok kerja** lintas anggota. |
| **Fokus Utama** | Pencatatan tugas harian individu, unggah bukti lapangan (*evidence*), dan validasi tanda tangan elektronik pimpinan. | Koordinasi jadwal bersama, pembagian tugas anggota tim, alur kerja kolaboratif, dan pemantauan progres kelompok. |
| **Mekanisme Akses** | Gerbang layar kunci **6 digit PIN** berbasis sesi browser yang cepat tanpa alur manajemen multi-akun yang rumit. | Sistem autentikasi **multi-user** dengan pembagian peran (*role*), hak akses tim, dan ruang kerja bersama. |

---

### Arsitektur Sistem: Ringan, Gratis, dan Saling Terhubung

Alih-alih membangun sistem rumit yang membutuhkan biaya sewa server bulanan, aplikasi ini dirancang menggunakan arsitektur *serverless* dengan memadukan empat layanan gratis yang saling melengkapi:

1. **GitHub Codespaces & Cloudflare Pages (Frontend & PWA):** Tempat menulis kode berbasis HTML, Tailwind CSS, dan JavaScript murni, lalu menayangkannya secara instan dengan dukungan *Progressive Web App* (PWA) agar bisa diinstal langsung di layar utama HP Android.
2. **Layar Kunci PIN (Access Control):** Karena bersifat pribadi dan dipakai langsung tanpa halaman login yang berbelit, pintu masuk aplikasi dilindungi layar kunci 6 digit PIN berbasis sesi browser.
3. **Supabase (Database Realtime):** Menyimpan seluruh catatan teks kegiatan, waktu pelaksanaan, status persetujuan, gambar tanda tangan elektronik (*base64*), serta tautan bukti dokumentasi.
4. **Google Apps Script & Google Drive (File Storage):** Menjadi jembatan untuk menerima unggahan foto lapangan atau dokumen PDF dari aplikasi web, menyimpannya ke folder khusus di Google Drive, lalu mengembalikan tautan file tersebut ke Supabase.

```text
[Aplikasi Web / Android PWA (Cloudflare Pages)]
       │
       ├──► (1) Catatan Teks, Status & TTD ──► [Supabase PostgreSQL]
       │
       └──► (2) Upload Foto/PDF Evidence ───► [Google Apps Script] ──► [Google Drive]
                                                       │
                                                       └──► Mengembalikan Link File ke Supabase
```

---

### Tahap 1: Membangun Jembatan Google Drive dengan Apps Script

Database gratisan biasanya memiliki batas kapasitas penyimpanan file yang ketat. Untuk menyiasatinya, seluruh file bukti kegiatan (*evidence*) diarahkan langsung ke kuota Google Drive melalui Google Apps Script yang di-deploy sebagai *Web App*.

Ketika pengguna mengunggah foto atau PDF dari aplikasi, browser mengubah file tersebut menjadi teks Base64 dan mengirimkannya lewat metode `POST` ke skrip berikut:

```javascript
function doPost(e) {
  try {
    var data = JSON.parse(e.postData.contents);
    var folderId = "ID_FOLDER_GOOGLE_DRIVE";
    var folder = DriveApp.getFolderById(folderId);
    
    var contentType = data.mimeType;
    var base64Data = data.fileData.split(",")[1];
    var blob = Utilities.newBlob(Utilities.base64Decode(base64Data), contentType, data.fileName);
    
    var file = folder.createFile(blob);
    file.setSharing(DriveApp.Access.ANYONE_WITH_LINK, DriveApp.Permission.VIEW);
    
    return ContentService.createTextOutput(JSON.stringify({
      status: "success",
      fileUrl: file.getUrl(),
      fileName: file.getName()
    })).setMimeType(ContentService.MimeType.JSON);
    
  } catch (error) {
    return ContentService.createTextOutput(JSON.stringify({
      status: "error",
      message: error.toString()
    })).setMimeType(ContentService.MimeType.JSON);
  }
}
```

Dengan mengatur izin akses ke *Anyone with the link*, setiap file yang masuk otomatis mendapatkan URL pratinjau yang bisa langsung dibuka dari tabel *dashboard* tanpa perlu mencari-cari file secara manual di Drive.

---

### Tahap 2: Menyiapkan Database Realtime di Supabase

Agar catatan yang diinput melalui ponsel saat di lapangan langsung muncul ketika dibuka di laptop—begitu pula saat pimpinan melakukan validasi tanda tangan—penyimpanan lokal browser (`localStorage`) digantikan oleh tabel `logbook` di Supabase.

Struktur tabel dibuat menggunakan perintah SQL berikut:

```sql
create table if not exists public.logbook (
  id text primary key,
  tanggal text not null,
  jam text not null,
  petugas text not null,
  kegiatan text not null,
  output text not null,
  status text default 'Menunggu',
  ttd text default '',
  ttd_waktu text default '',
  evidence_url text default '',
  evidence_name text default '',
  created_at timestamp with time zone default timezone('utc'::text, now())
);

alter table public.logbook enable row level security;

create policy "Akses penuh logbook pribadi"
on public.logbook for all using (true) with check (true);
```

---

### Tahap 3: Antarmuka Responsif Android, Tanda Tangan Online, & Kunci PIN

Seluruh proses pengembangan kode dilakukan langsung melalui browser menggunakan GitHub Codespaces. Antarmuka dibagi menjadi tiga bagian utama:

* **Dashboard:** Menampilkan *donut chart* (Chart.js) progres harian antara kegiatan yang sudah disetujui dan yang masih menunggu validasi, ringkasan angka, tabel aktivitas lengkap, serta tombol **Export PDF** untuk mencetak laporan bersih.
* **Task / Tugas:** Formulir pencatatan harian yang dilengkapi kanvas tanda tangan layar sentuh (`SignaturePad`) serta daftar tugas dengan tombol hapus (*trash icon*) untuk mengoreksi entri yang keliru.
* **Evidence (Drive):** Formulir unggah foto/dokumen yang terhubung langsung ke tugas terkait dan galeri arsip tautan Google Drive.

#### 1. Kunci PIN Layar Awal
Untuk menjaga privasi tanpa membebani pengguna dengan halaman login berulang, aplikasi dipasangi gerbang PIN 6 digit yang disimpan per sesi (`sessionStorage`):

```javascript
const APP_PIN = "135246";

if (sessionStorage.getItem("elogbook_unlocked") === "true") {
  document.getElementById("pin-screen")?.classList.add("hidden");
}

function checkPin(e) {
  e.preventDefault();
  if (document.getElementById("pin-input").value === APP_PIN) {
    sessionStorage.setItem("elogbook_unlocked", "true");
    document.getElementById("pin-screen").classList.add("hidden");
    loadFromSupabase();
  } else {
    document.getElementById("pin-error").classList.remove("hidden");
  }
}
```

#### 2. Kanvas Tanda Tangan & Validasi Pimpinan
Pimpinan dapat memverifikasi pekerjaan langsung dari layar ponsel atau laptop. Agar layar tidak ikut bergulir saat jari menggambar tanda tangan di layar sentuh Android, elemen `<canvas>` diberi aturan CSS `touch-action: none;`. Hasil coretan dikonversi menjadi Data URL gambar dan diperbarui ke baris data di Supabase:

```javascript
async function submitModalSignature() {
  if (modalPad.isEmpty()) return alert('Bubuhkan tanda tangan dulu.');
  const ttdData = modalPad.toDataURL();
  const waktu = new Date().toLocaleString('id-ID', { dateStyle: 'short', timeStyle: 'short' });

  const { error } = await db
    .from('logbook')
    .update({ ttd: ttdData, status: 'Disetujui', ttd_waktu: waktu })
    .eq('id', activeSignId);

  if (!error) {
    closeSignModal();
    await loadFromSupabase();
  }
}
```

#### 3. Menjadi Aplikasi Android (PWA) via Cloudflare Pages
Seluruh file statis (`index.html`, `app.js`, `manifest.json`, dan `sw.js`) di-hosting secara otomatis melalui Cloudflare Pages yang terhubung langsung dengan repositori GitHub. Setiap perubahan kode yang di-push ke GitHub otomatis memperbarui aplikasi dalam hitungan detik.

Dengan menambahkan `manifest.json` dan *Service Worker* sederhana, browser Chrome di Android mengenali situs ini sebagai *Progressive Web App* (PWA) sehingga dapat diinstal langsung ke layar utama (*Home Screen*) layaknya aplikasi *native* tanpa bilah alamat browser.

---

### Penutup

Dari ide sederhana agar catatan harian tidak tercecer, **E-Logbook** kini menjadi asisten kerja pribadi yang menyatukan pencatatan tugas, bukti foto di Google Drive, validasi tanda tangan digital, hingga ekspor laporan PDF dalam satu genggaman—sebuah catatan digital kecil untuk terus melawan lupa.

---

Kembali ke [[craft/index|Project Showcase]], bandingkan dengan [[craft/team-hub-01-overview|Team-Hub Workspace]], atau lihat peta keterkaitannya di [[knowledge-graph|Knowledge Graph]].
