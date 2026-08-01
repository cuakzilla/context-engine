# Architecture

The full methodology has four conceptual layers. This repository implements the
first — the generation core — as running code; the other two are orchestration
and strategy that sit around it.

```
┌─────────────────────────────────────────────────────────────┐
│  1. CONTEXT ENGINE   (this repo — code)                      │
│     brief + brand memory ──► per-channel prompt ──► LLM      │
│                                                              │
│  2. MULTICHANNEL OUTPUT   (this repo — code)                 │
│     validated content for Instagram / LinkedIn / WhatsApp /  │
│     Email, each against its own constraints                  │
│                                                              │
│  3. AUTOMATION   (methodology — not in this repo)            │
│     scheduling / publishing / hand-off to the team           │
│                                                              │
│  4. GROWTH LOOP   (methodology — see growth-loop.md)         │
│     the published work compounds into the next client        │
└─────────────────────────────────────────────────────────────┘
```

## How the code maps to layer 1–2

| Concern | Module |
|---|---|
| The minimal input (brief) and outputs | `app/schemas.py` |
| Brand memory as data, loaded from files | `app/brand.py`, `brands/*.yaml` |
| Channel rules as data | `app/channels.py` |
| Assembling the context into prompts | `app/assembler.py`, `prompts/*.md` |
| Calling a model (swappable, no framework) | `app/llm/` |
| Verifying the output against constraints | `app/validation.py` |
| Wiring it together | `app/engine.py`, `app/main.py` |

## Design choices

- **Brand as a file, not code.** Adding a brand is a YAML file; the engine never
  changes.
- **Prompts as files.** The wording of the context is editable without touching
  Python.
- **Channels as structured data.** Their constraints are enforced after
  generation, not merely requested in prose.
- **No orchestration framework.** Prompt assembly is explicit string
  composition, so exactly what the model receives is visible and testable.
