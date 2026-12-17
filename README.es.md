<p align="center"><img src="assets/demo.gif" alt="ARA 1086 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1086 logo" width="120"></p>

# ARA 1086 — Guía de Alumbrado Público

**Elige el tipo de vía y recibe potencia LED, distancia entre postes y estimaciones honestas.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1086/actions/workflows/ci.yml/badge.svg)

## Qué hace

ARA 1086 orienta decisiones prácticas de alumbrado público: para vías arteriales, colectoras, locales y peatonales recomienda potencia LED, altura y distancia entre postes para una iluminancia objetivo, y estima postes necesarios, energía por año, costos de energía e instalación y CO₂ para la longitud de tu vía.

- Guía de elección como héroe: tarjetas por tipo de vía, control de longitud y lados
- Tabla de reglas transparente, idéntica en página, CLI y API
- Interfaz trilingüe EN (por defecto) / PT / ES con preferencia guardada
- CLI + API JSON local, demo determinista sin conexión, gráfico SVG del propio código

## Interfaz

![ARA 1086](assets/print.png)

## Gráfico generado por el propio código

![chart](assets/grafico.svg)

## Cómo ejecutarlo

Sin dependencias externas. Solo biblioteca estándar. (Python 3, solo biblioteca estándar)

```bash
./bin/ara1086 demo
./bin/ara1086 guide exemplo/via.json
./bin/ara1086 grafico assets/grafico.svg
./bin/ara1086 serve   # http://127.0.0.1:10860
make check
```

## Demo determinista

```text
ARA 1086 — Public Lighting Guide (demo, 2026-12-17)
- arterial     2400 m x2  LED 150 W  spacing 38 m  poles 126  target 30 lux  79333 kWh/year  energy 67433/year  install 529200
- collector    1200 m x1  LED 100 W  spacing 32 m  poles  38  target 20 lux  15950 kWh/year  energy 13558/year  install 159600
- local         800 m x1  LED  60 W  spacing 26 m  poles  31  target 12 lux  7807 kWh/year  energy 6636/year  install 130200
- pedestrian    450 m x1  LED  35 W  spacing 18 m  poles  25  target 8 lux  3673 kWh/year  energy 3122/year  install 105000
```

## Ejemplo de entrada

Consulta [`exemplo/`](exemplo/) — datos ficticios y fijos (fecha de referencia 2026-12-17), totalmente sin conexión.

## API local

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1086","porta":10860}` |
| GET | `/api/demo` | deterministic demo summary |
| POST | `/api/guide` | `{"road_type":"collector","length_m":1200,"sides":1}` |

## Pruebas

```bash
make test
make check   # tests + chart byte-for-byte diff + demo + example
```

## Privacidad

Funciona solo en `127.0.0.1`, sin conexión, sin telemetría, sin CDN y sin nube. Tus datos nunca salen de tu máquina. La interfaz es trilingüe (EN por defecto, PT, ES) con la preferencia guardada en `localStorage`.

## Límites honestos

Tabla de reglas ilustrativa para decisiones iniciales, con tarifa y costo de instalación ficticios. **No** sustituye las normas oficiales de alumbrado, la empresa eléctrica ni un proyectista habilitado.

## Licencia

MIT © 2026 allyxzs. Consulta [LICENSE](LICENSE).
