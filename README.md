# cuacaplain

Prakiraan cuaca 3 hari per kelurahan/desa dari **data terbuka BMKG**,
di terminal. Tanpa dependensi, Python 3.9+.

## Pakai

```bash
pip install cuacaplain
cuacaplain 31.71.03.1001
```

Angka itu kode wilayah administrasi tingkat IV (kelurahan/desa)
sesuai Kemendagri, contoh di atas Kelurahan Kemayoran, Jakarta Pusat.
Cari kode wilayahmu di daftar kode wilayah Kemendagri.

Offline dari file JSON respons BMKG yang sudah kamu simpan:

```bash
cuacaplain --file respons-bmkg.json
```

## Ketentuan data

Data berasal dari BMKG dan ketentuan BMKG mewajibkan pencantuman
BMKG sebagai sumber data — CLI ini selalu mencetaknya. Batas akses
BMKG 60 permintaan per menit per IP; CLI ini satu permintaan per
jalan. Prakiraan dapat berubah dan bukan peringatan dini; untuk
keputusan keselamatan ikuti kanal resmi BMKG. Proyek ini independen,
tidak berafiliasi dengan BMKG.

## Lisensi

MIT
