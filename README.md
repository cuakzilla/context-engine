# context-engine

Turn a one-line brief into a publishable multichannel content package —
Instagram, LinkedIn, WhatsApp, Email — using **Context Engineering**: the engine
assembles a brand's role, tone, constraints, memory and quality criteria around
the brief, generates per channel, and validates each output against that
channel's rules.

> **Scope.** A reference implementation of a Context Engineering content system,
> extracted and **anonymized** from a system I run for regional clients in
> Mexico. All brands, data, and metrics in this repo are fictitious and
> illustrative. The methodology behind it is documented in [`docs/`](docs/).

## The problem

A marketing team adapts every event or campaign to several channels by hand —
hours per event, the same work repeated. The gap isn't creativity; it's
infrastructure. This engine is that infrastructure: brand memory in, publishable
multichannel content out, on-brand and consistent, without depending on
inspiration or availability.

## Context Engineering, not prompt engineering

Prompt engineering tunes one instruction. Context engineering assembles the whole
environment the model reasons inside. This engine encodes seven elements —
**role, objective, constraints, brand memory, format, quality criteria, and
feedback** — and each maps to real code:

- role / objective / constraints / brand memory / quality criteria → the system
  prompt, assembled in `app/assembler.py` from a brand file
- format → per-channel rules as structured data in `app/channels.py`
- feedback → output validation against those rules in `app/validation.py`

A **brand is a file** (`brands/*.yaml`), so adding one needs no code change.
**Prompts are files** (`prompts/*.md`), so the wording of the context is tunable
without touching Python. There is **no orchestration framework** — assembly is
explicit, so exactly what the model receives is visible and testable.

## What it produces

For each channel, the engine returns the content plus a check: word count,
whether it's within the channel's limit, and warnings (missing hashtags where
required, no detectable call to action). It doesn't just trust the model — it
verifies the output. Channels and their rules:

| Channel | Word limit | Hashtags | CTA |
|---|---|---|---|
| Instagram | 150 | required | required |
| LinkedIn | 200 | — | required |
| WhatsApp | 80 | — | required |
| Email | 120 | — | required |

## Quickstart

Requires Python 3.11+.

```bash
git clone https://github.com/cuakzilla/context-engine.git
cd context-engine
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# Runs with the fake backend (no key) so you can see the shape immediately:
python scripts/demo.py

# For real content, set a provider and key:
export LLM_BACKEND=anthropic ANTHROPIC_API_KEY=sk-...   # or openai / OPENAI_API_KEY
python scripts/demo.py
```

As an API:

```bash
uvicorn app.main:app --reload

curl -s -X POST http://localhost:8000/generate -H "content-type: application/json" \
  -d '{"brand_id":"example_isp","topic":"Nueva cobertura de fibra en la sierra."}'
```

Response (shape):

```json
{
  "brand_id": "example_isp",
  "brand_name": "NorConecta",
  "channels": [
    {"channel": "instagram", "content": "...", "word_count": 42,
     "within_limits": true, "warnings": []}
  ]
}
```

The default backend needs no API key. The repo is bilingual by design: the code,
README and methodology docs are in English; the prompts, brand configs, and
generated content are in Spanish, because the product serves Spanish-language
markets.

## Tests

**28 tests, all passing**, plus one real-LLM integration test that runs when a
provider key is set and skips otherwise:

```bash
pip install -r requirements-dev.txt
pytest
```

Coverage follows the architecture:
- `test_assembler.py` — the context-engineering assembly: brand memory,
  constraints and quality criteria actually reach the prompt.
- `test_channels.py` / `test_brand.py` — channel specs and brand loading.
- `test_validation.py` — the feedback layer: length, hashtags, CTA.
- `test_engine.py` — end to end with a deterministic fake LLM.
- `test_api.py` — endpoint status codes (200 / 404 / 422) and shape.
- `test_llm_integration.py` — the real provider path; skips without a key.

## Project structure

```
app/
  main.py            FastAPI: /generate, /health
  engine.py          orchestration (assemble → generate → validate)
  assembler.py       the Context Engineering layer
  brand.py           BrandContext model + loader
  channels.py        channel specs as data
  validation.py      output verification (the feedback element)
  schemas.py         request/response types
  llm/               fake | anthropic | openai (no framework)
brands/              anonymized example brands (fictitious)
prompts/             editable prompt templates
docs/                methodology, architecture, growth loop
templates/           commercial & legal templates (blank, MX/LFPDPPP)
scripts/demo.py      run a brief through an example brand
tests/               28 tests
```

## Documentation

- [`docs/methodology.md`](docs/methodology.md) — Context Engineering's seven
  elements, Behavioral Copywriting, Storyselling.
- [`docs/architecture.md`](docs/architecture.md) — the layered design and how the
  code maps to it.
- [`docs/growth-loop.md`](docs/growth-loop.md) — the growth-loop model the system
  serves.

## Commercial & legal templates

A productized service needs more than code. [`templates/`](templates/) holds the
blank, reusable paperwork that wraps the engine — a service agreement (SOW), a
quote with blank rate fields, a discovery/qualification form, a privacy notice
(structured for Mexico's LFPDPPP), and an NDA. All fields, provider identity and
rates are left blank to fill in. **These are not legal advice** — have a licensed
attorney review and adapt them before use. See [`templates/README.md`](templates/README.md).

## Limitations (honest)

- **Generation core only.** Scheduling, publishing, and the growth-loop strategy
  around it are methodology, not code (see the docs).
- **Validation is heuristic.** The CTA check flags likely-missing calls to
  action; it doesn't prove intent. Length and hashtag checks are exact.
- **One LLM call per channel.** Simple and transparent; a batched or single-call
  variant would trade clarity for fewer requests.
- **Spanish-tuned prompts.** The templates target Spanish-language output; other
  languages need prompt variants.
- **No retry/repair loop.** If an output violates a constraint, the engine reports
  it rather than automatically regenerating.

## License

MIT.
