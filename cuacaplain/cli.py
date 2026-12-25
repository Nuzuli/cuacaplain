"""cuacaplain: prakiraan cuaca BMKG open data, tanpa dependensi.

Ketentuan BMKG: cantumkan BMKG sebagai sumber data, batas 60
permintaan per menit per IP. CLI ini satu permintaan per jalan dan
selalu mencetak atribusi.
"""
import argparse
import json
import re
import sys
import urllib.request

ENDPOINT = "https://www.bmkg.go.id/publik/cuaca/{adm4}"
ADM4_RE = re.compile(r"^\d{2}\.\d{2}\.\d{2}\.\d{4}$")


def ambil(adm4, opener=urllib.request.urlopen):
    if not ADM4_RE.match(adm4):
        raise ValueError("kode wilayah harus format 00.00.00.0000 (adm4)")
    req = urllib.request.Request(
        ENDPOINT.format(adm4=adm4),
        headers={"User-Agent": "cuacaplain/0.1.0"},
    )
    with opener(req, timeout=15) as resp:
        return json.loads(resp.read().decode("utf-8"))


def format_prakiraan(data):
    lokasi = data.get("lokasi", {})
    nama = ", ".join(
        str(lokasi[k]) for k in ("desa", "kecamatan", "kotkab", "provinsi")
        if lokasi.get(k)
    ) or "lokasi tidak diketahui"
    baris = [f"Prakiraan cuaca: {nama}"]
    for hari in data.get("data", [{}])[0].get("cuaca", []):
        for slot in hari:
            waktu = slot.get("local_datetime", "?")
            desc = slot.get("weather_desc", "?")
            suhu = slot.get("t", "?")
            lembap = slot.get("hu", "?")
            angin = slot.get("ws", "?")
            baris.append(
                f"{waktu}  {desc}, {suhu}°C, kelembapan {lembap}%, "
                f"angin {angin} km/jam"
            )
    baris.append("Sumber data: BMKG (data terbuka BMKG)")
    return "\n".join(baris)


def main(argv=None):
    p = argparse.ArgumentParser(
        prog="cuacaplain",
        description="Prakiraan cuaca 3 hari per kelurahan/desa dari BMKG.",
    )
    p.add_argument("adm4", nargs="?",
                   help="kode wilayah tingkat IV, contoh 31.71.03.1001")
    p.add_argument("--file", help="baca respons JSON BMKG dari file (offline)")
    args = p.parse_args(argv)
    try:
        if args.file:
            with open(args.file, encoding="utf-8") as f:
                data = json.load(f)
        elif args.adm4:
            data = ambil(args.adm4)
        else:
            p.error("isi kode adm4 atau --file")
    except (ValueError, OSError) as e:
        print(f"cuacaplain: {e}", file=sys.stderr)
        return 1
    print(format_prakiraan(data))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
