p = "content/craft/membangun-taman-digital.md"
txt = open(p, encoding="utf-8").read()

old_block = """Saya merancang struktur navigasi *sidebar* kiri permanen layaknya ruang kerja arsitektural agar pengunjung dapat langsung menjelajahi empat pilar utama:

* **About:** Pintu perkenalan mengenai siapa saya, nilai yang dipegang, dan kanal untuk terhubung.
* **Craft:** Galeri karya nyata dan catatan rekayasa di balik proyek-proyek digital yang saya bangun (seperti Team-Hub dan PIN DINSOSP3A).
* **Future Blueprint:** Peta jalan visi jangka panjang dan arah pengembangan ke depan.
* **MindMap:** Jaringan catatan belajar dan konsep yang saling bertautan."""

new_block = """Saya merancang struktur navigasi *sidebar* kiri permanen layaknya ruang kerja arsitektural agar pengunjung dapat menjelajahi seluruh ekosistem pengetahuan dengan alur yang alami:

* **Home:** Dasbor utama yang menampilkan karya digital aktif beserta status pengembangan dan akses langsung menuju setiap aplikasi.
* **EXPLORE (Lima Ruang Eksplorasi):**
  * **Knowledge Graph:** Peta jaringan visual interaktif yang menghubungkan seluruh simpul catatan dan relasinya secara otomatis.
  * **Project Showcase:** Galeri karya nyata dan studi kasus rekayasa di balik aplikasi yang dibangun (seperti **SI-INUK**, **PIN DINSOSP3A**, dan **Team-Hub**).
  * **Ideas & Insights:** Kerangka gagasan payung dan pemikiran sistemik lintas proyek.
  * **Future Blueprint:** Peta jalan visi jangka panjang dan cetak biru integrasi sistem ke depan.
  * **Digital Notes:** Catatan teknis, proses pembelajaran, refleksi lapangan, hingga arsip evaluasi (*post-mortem*).
* **About & Contact:** Ruang perkenalan profil, perjalanan karier, serta kanal terbuka untuk berdiskusi dan berkolaborasi."""

assert old_block in txt, "Blok teks lama tidak ditemukan di content/craft/membangun-taman-digital.md!"
txt = txt.replace(old_block, new_block, 1)
open(p, "w", encoding="utf-8").write(txt)
print("SUKSES! Deskripsi struktur menu di membangun-taman-digital.md telah diselaraskan.")
