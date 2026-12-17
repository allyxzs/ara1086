<p align="center"><img src="assets/demo.gif" alt="ARA 1086 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1086 logo" width="120"></p>

# ARA 1086 — Guia de Iluminação Pública

**Escolha o tipo de via e receba potência do LED, espaçamento dos postes e estimativas honestas.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1086/actions/workflows/ci.yml/badge.svg)

## O que faz

O ARA 1086 orienta decisões práticas de iluminação pública: para vias arteriais, coletoras, locais e de pedestres, recomenda potência do LED, altura e espaçamento dos postes para uma iluminância-alvo, e estima postes necessários, energia por ano, custos de energia e instalação e CO₂ para o comprimento da sua via.

- Guia de escolha como herói: cartões por tipo de via, slider de comprimento e lados
- Tabela de regras transparente, idêntica na página, no CLI e na API
- Interface trilíngue EN (padrão) / PT / ES com preferência salva
- CLI + API JSON local, demo determinística offline, gráfico SVG do próprio código

## Interface

![ARA 1086](assets/print.png)

## Gráfico gerado pelo próprio código

![chart](assets/grafico.svg)

## Como rodar

Sem dependências externas. Só biblioteca padrão. (Python 3, só biblioteca padrão)

```bash
./bin/ara1086 demo
./bin/ara1086 guide exemplo/via.json
./bin/ara1086 grafico assets/grafico.svg
./bin/ara1086 serve   # http://127.0.0.1:10860
make check
```

## Demo determinística

```text
ARA 1086 — Public Lighting Guide (demo, 2026-12-17)
- arterial     2400 m x2  LED 150 W  spacing 38 m  poles 126  target 30 lux  79333 kWh/year  energy 67433/year  install 529200
- collector    1200 m x1  LED 100 W  spacing 32 m  poles  38  target 20 lux  15950 kWh/year  energy 13558/year  install 159600
- local         800 m x1  LED  60 W  spacing 26 m  poles  31  target 12 lux  7807 kWh/year  energy 6636/year  install 130200
- pedestrian    450 m x1  LED  35 W  spacing 18 m  poles  25  target 8 lux  3673 kWh/year  energy 3122/year  install 105000
```

## Exemplo de entrada

Veja [`exemplo/`](exemplo/) — dados fictícios e fixos (data de referência 2026-12-17), totalmente offline.

## API local

| Método | Rota | Descrição |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1086","porta":10860}` |
| GET | `/api/demo` | deterministic demo summary |
| POST | `/api/guide` | `{"road_type":"collector","length_m":1200,"sides":1}` |

## Testes

```bash
make test
make check   # tests + chart byte-for-byte diff + demo + example
```

## Privacidade

Roda só em `127.0.0.1`, offline, sem telemetria, sem CDN e sem nuvem. Seus dados nunca saem da sua máquina. A interface é trilíngue (EN padrão, PT, ES) com a preferência salva em `localStorage`.

## Limites honestos

Tabela de regras ilustrativa para decisões iniciais, com tarifa e custo de instalação fictícios. **Não** substitui normas oficiais de iluminação, a concessionária nem projetista habilitado.

## Licença

MIT © 2026 allyxzs. Veja [LICENSE](LICENSE).
