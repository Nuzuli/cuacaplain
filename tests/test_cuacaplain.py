import io
import json
import unittest

from cuacaplain.cli import ambil, format_prakiraan

CONTOH = {
    "lokasi": {"desa": "Kemayoran", "kecamatan": "Kemayoran",
               "kotkab": "Jakarta Pusat", "provinsi": "DKI Jakarta"},
    "data": [{"cuaca": [[
        {"local_datetime": "2026-12-25 13:00:00", "weather_desc": "Cerah",
         "t": 31, "hu": 70, "ws": 10},
    ]]}],
}


class TesCuaca(unittest.TestCase):
    def test_format_dan_atribusi(self):
        out = format_prakiraan(CONTOH)
        self.assertIn("Kemayoran", out)
        self.assertIn("Cerah", out)
        self.assertIn("Sumber data: BMKG", out)

    def test_kode_salah_ditolak(self):
        with self.assertRaises(ValueError):
            ambil("jakarta")

    def test_ambil_memakai_endpoint_bmkg(self):
        dilihat = {}

        class Resp(io.BytesIO):
            def __enter__(self):
                return self

            def __exit__(self, *a):
                return False

        def opener(req, timeout=None):
            dilihat["url"] = req.full_url
            return Resp(json.dumps(CONTOH).encode())

        data = ambil("31.71.03.1001", opener=opener)
        self.assertEqual(
            dilihat["url"],
            "https://www.bmkg.go.id/publik/cuaca/31.71.03.1001")
        self.assertEqual(data["lokasi"]["desa"], "Kemayoran")


if __name__ == "__main__":
    unittest.main()
