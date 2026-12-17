"""CLI: demo | guide <file.json> | grafico [out.svg] | serve | --version."""
import json
import sys

from . import __version__
from .core import demo, guide
from .grafico import chart_svg
from .server import serve

TITLES = {
    "en": "ARA 1086 — Public Lighting Guide (demo, 2026-12-17)",
    "pt": "ARA 1086 — Guia de Iluminação Pública (demo, 2026-12-17)",
    "es": "ARA 1086 — Guía de Alumbrado Público (demo, 2026-12-17)",
}


def show(rows, lang="en"):
    print(TITLES.get(lang, TITLES["en"]))
    for r in rows:
        print(f"- {r['road_type']:<11} {r['length_m']:>5.0f} m x{r['sides']}  "
              f"LED {r['led_watts']:>3} W  spacing {r['spacing_m']} m  poles {r['poles']:>3}  "
              f"target {r['target_lux']} lux  {r['kwh_year']:.0f} kWh/year  "
              f"energy {r['energy_cost_year']:.0f}/year  install {r['install_cost']:.0f}")


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    lang = "en"
    if "--lang" in args:
        i = args.index("--lang")
        if i + 1 < len(args):
            lang = args[i + 1]
    cmd = args[0] if args else "demo"
    if cmd in ("--version", "version"):
        print(f"ara1086 {__version__}")
    elif cmd == "demo":
        show(demo(), lang)
    elif cmd in ("guide", "guiar"):
        if len(args) < 2:
            print("usage: ara1086 guide exemplo/via.json", file=sys.stderr)
            return 2
        with open(args[1], encoding="utf-8") as fh:
            data = json.load(fh)
        show([guide(data["road_type"], float(data["length_m"]),
                    int(data.get("sides", 1)))], lang)
    elif cmd == "grafico":
        out = args[1] if len(args) > 1 else "assets/grafico.svg"
        with open(out, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(chart_svg())
        print("wrote", out)
    elif cmd == "serve":
        serve()
    else:
        print("commands: demo | guide <file.json> | grafico [out.svg] | serve | "
              "--version [--lang en|pt|es]", file=sys.stderr)
        return 2
    return 0
