[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

# ARA 2014 — Surgical Robot Explainer

![logo](assets/logo.svg)

**Precision with a human hand always in command.**

## What it does

Explains surgical robot systems through precision, latency, tremor filtering and human override, scoring how ready and how controllable each setup is.

> Educational explainer only: it does not replace surgeons, clinical judgment, device manuals or hospital protocols.

Input format: JSON `{"items":[{"name": "...", `precision_mm` (Precision (mm, lower is finer)), `latency_ms` (Latency (ms)), `tremor_filter_pct` (Tremor filter (%)), `human_override_pct` (Human override (%))}]}`. Each item gets a 0–100 score, a level (`strong`/`steady`/`review`), flags, and estimated setup minutes; the summary reports count, average, best item, items needing attention and total derived.

## Screenshot

![print](assets/print.png)

## Demo (deterministic, offline, fictional data)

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
   "name": "Robotic-assisted laparoscopy console",
   "score": 84.0,
   "level": "strong",
   "derived": 25.2,
   "flags": [
    "strong"
   ]
  },
  {
   "name": "Orthopedic guidance arm",
   "score": 85.3,
   "level": "strong",
   "derived": 23.2,
   "flags": [
    "strong"
   ]
  },
  {
   "name": "Microsurgery teleoperation",
   "score": 85.8,
   "level": "strong",
   "derived": 27.5,
   "flags": [
    "strong"
   ]
  },
  {
   "name": "Endoscopy navigation aid",
   "score": 70.5,
   "level": "steady",
   "derived": 26.4,
   "flags": []
  },
  {
   "name": "Surgical training simulator",
   "score": 69.5,
   "level": "steady",
   "derived": 24.0,
   "flags": []
  }
 ],
 "summary": {
  "count": 5,
  "average": 79.0,
  "best": "Microsurgery teleoperation",
  "caution": 3,
  "total_derived": 126.3
 }
}
```

## Score chart

![grafico](assets/grafico.svg)

## API

- `GET /api/health` → `{"ok":true,"agente":"ara2014","porta":20140}`
- `GET /api/demo` → demo analysis JSON
- `POST /api/explain` with the input JSON above → analysis JSON

The web UI is fully trilingual (EN/PT/ES selector, preference saved in localStorage, English by default).

## Tests

```bash
make check
```

## Privacy

Local and private: the server binds only to 127.0.0.1:20140, no external network, no CDN, no telemetry, standard library only, zero dependencies.

## Honest limits

Scores are transparent weighted estimates from the four inputs, not measurements. Derived values are planning estimates; validate with real data and qualified professionals before acting.

## License

MIT © 2026 allyxzs — see [LICENSE](LICENSE).
