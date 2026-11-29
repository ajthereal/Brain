---
type: spec
status: active
updated: 2026-11-29
summary: "Backup copy of the refresh skill instructions"
aliases: []
links: ["[[refresh]]"]
---
# Refresh (source backup)

> Verbatim backup of the refresh skill. Edit the skill itself, then refresh this copy. Secrets are redacted; one literal double-bracket in breakdown-editor was spaced so it is not read as a wiki link.

``````markdown
---
name: "refresh"
description: "Gunakan saat user ketik /refresh atau minta handover untuk pindah ke chat baru: hasilkan ringkasan compact siap copas, tanpa tool call."
---

# /refresh: handover compact untuk chat baru

Tujuan: user hemat token. Chat panjang = seluruh riwayat dikirim ulang tiap pesan. Handover ini memindahkan HANYA state yang penting ke chat baru yang kosong, supaya kualitas tetap bagus.

## Aturan keras
1. JANGAN panggil tool apa pun (tidak baca memory, tidak search, tidak baca file, tidak buat file). Tulis dari konteks chat yang sudah ada.
2. JANGAN ulang info yang sudah tersimpan di memory (profil, preferensi gaya, bisnis, keluarga, aturan umum). Chat baru sudah punya itu. Masukkan hanya yang spesifik untuk pekerjaan ini.
3. Tanpa pembuka, tanpa penutup panjang. Output = satu code block + satu baris instruksi.
4. Maksimal sekitar 250 kata. Padatkan: keputusan, bukan sejarah diskusi.
5. Jangan masukkan data sensitif (nomor kartu, password, token, API key). Tulis 'ada di <lokasi>' saja.
6. Bahasa: ikut bahasa user (Indonesia santai).

## Format isi code block

```
LANJUTAN CHAT: <nama pekerjaan>
Tujuan: <1 kalimat>
Status selesai: <poin singkat>
Sedang dikerjakan: <poin singkat + posisi terakhir>
Keputusan FINAL (jangan dibahas ulang): <poin>
Aturan khusus task ini: <hanya yang tidak ada di memory>
File/Link/Artifact: <nama + lokasi/URL, jangan salin isinya>
Blocker / pertanyaan terbuka: <poin atau 'tidak ada'>
Langkah berikutnya: <1-3 aksi konkret>
```

Bagian yang kosong dibuang, jangan ditulis 'tidak ada' kecuali blocker.

## Setelah code block
Satu baris: 'Buka chat baru, paste ini, lanjut.'

## Yang tidak boleh
- Menyalin isi file, kode panjang, atau draft penuh ke handover (cukup pointer; kalau draft belum tersimpan di mana pun, sebut itu sebagai peringatan satu baris).
- Menjelaskan cara kerja skill ini atau minta maaf.
``````
