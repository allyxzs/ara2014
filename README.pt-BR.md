[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

# ARA 2014 — Explicador de Robôs Cirúrgicos

![logo](assets/logo.svg)

**Precisão com a mão humana sempre no comando.**

## O que faz

Explica sistemas de robôs cirúrgicos por precisão, latência, filtro de tremor e controle humano, pontuando preparo e controlabilidade de cada configuração.

> Explicador educacional apenas: não substitui cirurgiões, julgamento clínico, manuais de equipamentos ou protocolos hospitalares.

Formato de entrada: JSON `{"items":[{"name": "...", `precision_mm` (Precisão (mm, menor é mais fino)), `latency_ms` (Latência (ms)), `tremor_filter_pct` (Filtro de tremor (%)), `human_override_pct` (Controle humano (%))}]}`. Each item gets a 0–100 score, a level (`strong`/`steady`/`review`), flags, and minutos estimados de preparação; the summary reports count, average, best item, items needing attention and total derived.

## Captura de tela

![print](assets/print.png)

## Demonstração (determinística, offline, dados fictícios)

```bash
./bin/ara2014 demo
./bin/ara2014 explain exemplo/items.json
./bin/ara2014 grafico assets/grafico.svg
./bin/ara2014 serve   # http://127.0.0.1:20140
./bin/ara2014 --version
```

```json
{
 "agent": "ara2014",
 "date": "2026-12-18",
 "items": [
  {
   "name": "Console de laparoscopia assistida por robô",
   "score": 84.0,
   "level": "strong",
   "derived": 25.2,
   "flags": [
    "strong"
   ]
  },
  {
   "name": "Braço de guia ortopédico",
   "score": 85.3,
   "level": "strong",
   "derived": 23.2,
   "flags": [
    "strong"
   ]
  },
  {
   "name": "Teleoperação de microcirurgia",
   "score": 85.8,
   "level": "strong",
   "derived": 27.5,
   "flags": [
    "strong"
   ]
  },
  {
   "name": "Auxílio de navegação em endoscopia",
   "score": 70.5,
   "level": "steady",
   "derived": 26.4,
   "flags": []
  },
  {
   "name": "Simulador de treinamento cirúrgico",
   "score": 69.5,
   "level": "steady",
   "derived": 24.0,
   "flags": []
  }
 ],
 "summary": {
  "count": 5,
  "average": 79.0,
  "best": "Teleoperação de microcirurgia",
  "caution": 3,
  "total_derived": 126.3
 }
}
```

## Gráfico de notas

![grafico](assets/grafico.svg)

## API

- `GET /api/health` → `{"ok":true,"agente":"ara2014","porta":20140}`
- `GET /api/demo` → demo analysis JSON
- `POST /api/explain` with the input JSON above → analysis JSON

The web UI is fully trilingual (EN/PT/ES selector, preference saved in localStorage, English by default).

## Testes

```bash
make check
```

## Privacidade

Local e privado: o servidor escuta só em 127.0.0.1:20140, sem rede externa, sem CDN, sem telemetria, só biblioteca padrão, zero dependências.

## Limites honestos

As notas são estimativas ponderadas transparentes das quatro entradas, não medições. Valores derivados são estimativas de planejamento; valide com dados reais e profissionais qualificados antes de agir.

## Licença

MIT © 2026 allyxzs — see [LICENSE](LICENSE).
