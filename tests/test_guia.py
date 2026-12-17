import json
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from guia_iluminacao.core import ROAD_TYPES, compare, demo, guide
from guia_iluminacao.grafico import chart_svg
from guia_iluminacao.server import handle
from guia_iluminacao.web import PAGE

ROOT = os.path.join(os.path.dirname(__file__), "..")


class TestCore(unittest.TestCase):
    def test_collector_recommendation(self):
        r = guide("collector", 1200, 1)
        self.assertEqual(r["led_watts"], 100)
        self.assertEqual(r["spacing_m"], 32)
        self.assertEqual(r["poles"], 38)
        self.assertGreater(r["kwh_year"], 0)

    def test_arterial_stronger_than_pedestrian(self):
        rows = {r["road_type"]: r for r in compare(1000)}
        self.assertGreater(rows["arterial"]["led_watts"], rows["pedestrian"]["led_watts"])
        self.assertGreater(rows["arterial"]["kwh_year"], rows["pedestrian"]["kwh_year"])
        self.assertEqual(set(rows), set(ROAD_TYPES))

    def test_sides_double_poles(self):
        self.assertEqual(guide("local", 800, 2)["poles"], guide("local", 800, 1)["poles"] * 2)

    def test_validation(self):
        with self.assertRaises(ValueError):
            guide("highway", 100)
        with self.assertRaises(ValueError):
            guide("local", 0)
        with self.assertRaises(ValueError):
            guide("local", 100, 3)

    def test_demo_and_chart(self):
        self.assertEqual(len(demo()), 4)
        self.assertEqual(chart_svg(), chart_svg())
        self.assertIn("kWh/year per km", chart_svg())


class TestServer(unittest.TestCase):
    def test_health_demo_guide_page(self):
        status, _, payload = handle("GET", "/api/health")
        self.assertEqual(status, 200)
        self.assertEqual(json.loads(payload), {"ok": True, "agente": "ara1086", "porta": 10860})
        status, _, payload = handle("GET", "/api/demo")
        self.assertEqual(len(json.loads(payload)["recommendations"]), 4)
        status, _, payload = handle("POST", "/api/guide",
                                    b'{"road_type":"local","length_m":800,"sides":1}')
        self.assertEqual(status, 200)
        self.assertEqual(json.loads(payload)["led_watts"], 60)
        status, _, _ = handle("POST", "/api/guide", b'{"road_type":"x","length_m":1}')
        self.assertEqual(status, 400)
        status, ctype, payload = handle("GET", "/")
        self.assertEqual(status, 200)
        self.assertIn("text/html", ctype)


class TestTrilingual(unittest.TestCase):
    def test_page_selector_and_titles(self):
        for marker in ('data-lang="en"', 'data-lang="pt"', 'data-lang="es"', "localStorage",
                       "ara1086-lang", "Public Lighting Guide",
                       "Guia de Iluminação Pública", "Guía de Alumbrado Público"):
            self.assertIn(marker, PAGE)

    def test_i18n_keys_equal(self):
        for key in ("{title:\"", "subtitle:\"", "choose:\"", "length:\"", "led:\"", "spacing:\"",
                    "poles:\"", "limits:\"", "arterial:\"", "pedestrian:\"", "ok:\"", "err:\""):
            self.assertEqual(PAGE.count(key), 3, f"key {key} must exist in en/pt/es")

    def test_readmes_exist_and_link(self):
        for name in ("README.md", "README.pt-BR.md", "README.es.md"):
            with open(os.path.join(ROOT, name), encoding="utf-8") as fh:
                text = fh.read()
            self.assertIn("README.pt-BR.md", text)
            self.assertIn("README.es.md", text)
            self.assertIn("assets/demo.gif", text)


if __name__ == "__main__":
    unittest.main()
