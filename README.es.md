[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

# ARA 2014 — Explicador de Robots Quirúrgicos

![logo](assets/logo.svg)

**Precisión con la mano humana siempre al mando.**

## Qué hace

Explica sistemas de robots quirúrgicos por precisión, latencia, filtro de temblor y control humano, puntuando preparación y controlabilidad de cada configuración.

> Explicador educativo solamente: no sustituye a cirujanos, juicio clínico, manuales de equipos ni protocolos hospitalarios.

Formato de entrada: JSON `{"items":[{"name": "...", `precision_mm` (Precisión (mm, menor es más fino)), `latency_ms` (Latencia (ms)), `tremor_filter_pct` (Filtro de temblor (%)), `human_override_pct` (Control humano (%))}]}`. Each item gets a 0–100 score, a level (`strong`/`steady`/`review`), flags, and minutos estimados de preparación; the summary reports count, average, best item, items needing attention and total derived.

## Captura de pantalla

![print](assets/print.png)

## Demostración (determinística, sin conexión, datos ficticios)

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
   "name": "Consola de laparoscopia asistida por robot",
   "score": 84.0,
   "level": "strong",
   "derived": 25.2,
   "flags": [
    "strong"
   ]
  },
  {
   "name": "Brazo de guía ortopédico",
   "score": 85.3,
   "level": "strong",
   "derived": 23.2,
   "flags": [
    "strong"
   ]
  },
  {
   "name": "Teleoperación de microcirugía",
   "score": 85.8,
   "level": "strong",
   "derived": 27.5,
   "flags": [
    "strong"
   ]
  },
  {
   "name": "Ayuda de navegación en endoscopia",
   "score": 70.5,
   "level": "steady",
   "derived": 26.4,
   "flags": []
  },
  {
   "name": "Simulador de entrenamiento quirúrgico",
   "score": 69.5,
   "level": "steady",
   "derived": 24.0,
   "flags": []
  }
 ],
 "summary": {
  "count": 5,
  "average": 79.0,
  "best": "Teleoperación de microcirugía",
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

## Pruebas

```bash
make check
```

## Privacidad

Local y privado: el servidor escucha solo en 127.0.0.1:20140, sin red externa, sin CDN, sin telemetría, solo biblioteca estándar, cero dependencias.

## Límites honestos

Las notas son estimaciones ponderadas transparentes de las cuatro entradas, no mediciones. Los valores derivados son estimaciones de planificación; valida con datos reales y profesionales cualificados antes de actuar.

## Licencia

MIT © 2026 allyxzs — see [LICENSE](LICENSE).
