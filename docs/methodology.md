# Methodology: Context Engineering for institutional communication

This engine is the code expression of a communication methodology. The method
matters as much as the model, so it is documented here — anonymized, with no real
client data.

## Positioning

The system is not "social media management." It is a **narrative growth system**:
infrastructure that turns what an organization *does* into what it can *say*,
consistently and on-brand, across channels. That framing changes who you compete
with and what the work is worth.

## The stack

| Discipline | The common version | The version this system applies |
|---|---|---|
| Storytelling | A post with a generic story | **Narrative Design** — activate the dormant narrative each brand already has |
| Copywriting | AIDA, bullets, CTAs | **Behavioral Copywriting** — match the receiver's specific cognitive bias |
| AI | Prompt engineering | **Context Engineering** — full context: role, objective, constraints, brand memory, format, quality criteria, feedback |
| Growth | One-off campaigns | **Growth Loops** — each satisfied client generates the next |
| Content | Scattered posts | **Content Systems** — infrastructure that doesn't depend on inspiration |

## Context Engineering — the seven elements

Prompt engineering tunes a single instruction. Context engineering assembles the
whole environment the model reasons inside. This repo encodes seven elements:

1. **Role** — who the system speaks as (`brand.role`).
2. **Objective** — what each piece is for (`brand.objective`).
3. **Constraints** — what to never do and always do (`brand.constraints`).
4. **Brand memory** — identity, value, and the dormant narrative to activate
   (`brand.dormant_narrative`, `brand.value_props`).
5. **Format** — the rules of each channel (`app/channels.py`).
6. **Quality criteria** — what "publishable" means (`brand.quality_criteria`).
7. **Feedback** — verifying the output against the constraints
   (`app/validation.py`).

The first four plus the sixth are assembled into the system prompt
(`app/assembler.py`); the fifth is enforced per channel; the seventh runs after
generation. That is the whole methodology, made executable.

## Storyselling — message structure

Each first-contact message follows a fixed arc (applies to any channel):

- **Hook** — a specific fact that stings, not an introduction.
- **Invisible problem** — the problem the client has but hasn't named.
- **Internal change** — what would have to change to solve it (education, not a
  pitch).
- **Proof** — a concrete demo, never a generic claim of experience.
- **New identity** — who the client becomes, not the product's features.

## Behavioral copywriting

Different receivers respond to different cognitive levers — loss aversion,
identity, authority, reciprocity. The technique is to select the lever that fits
the receiver and the moment, rather than writing one message for everyone. In
this repo that intent lives in the brand's `tone` and `constraints`, which steer
the model toward the right register.
