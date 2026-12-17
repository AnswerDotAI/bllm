# Project

- Native BasedPL (BPL) synchronous port of [fastllm](https://github.com/AnswerDotAI/fastllm) (`fastship` + pure BPL `.ipynb` notebooks exported to `.bpl` modules) with zero runtime dependencies beyond `basedpl`.
- Streaming and async are intentionally skipped while `•fetch` is synchronous.
- Library notebooks live in `ship/` (`00_utils.ipynb` through `07_chat.ipynb`, plus `index.ipynb`) using the pure `bpl` kernel—no `%%bpl` magic or Python boilerplate needed.
- Keep the interface as simple as possible: an LLM call is just a glyph (`⍙` for stateful chat + recursive tool loops, `∆` for one-shot completions), plus `ƒ` (`tool`) for compact tools.
- FastLLM supplies `vendor_mapping`, aliases and model metadata. Install the dev extra (`python-fastllm`) for export. `ship-export` generates `bllm/catalog.json` for offline BPL. Keep data changes in the upstream source or `_catalog.py`.
- `python -m bllm` launches native BPL with a session-local curl directory for deadlines and uses the installed FastLLM catalogue when available. Keep HTTP and model logic in the BPL notebooks.
- Run `ship-prepare` (`ship-export`, `ship-test`, `ship-clean`) before pushing.

# BPL Craft

- **Compact, readable BPL** — follow `https://bpl.fast.ai/style.html` and `https://bpl.fast.ai/composition.html`: prefer tacit trains (`f g`, `f g h`, `⊢.field`, `a f`, `f↢a`, `f↣#`), `⍚` (agenda), `⊘` (valences), `⍥` (over), `⍨` (commute/self), `¨` (each), `/` (reduce), `⁝` (tricolon), `ˢ` (tight enclose), and `⍬:⍬` (empty record).
- **No `.py` / `.np` escape hatches** — stay 100% in native BPL (`•fetch`, `•json`/`•json⁻`, `•host`, `•r`, `•replace`, `•ucs`, `•c`, `•uuid`, `•time`, `•delay`, `•nget`, `•mime`, `•signal` / `::`).
- **JSON type precision**:
  - Use `ₓ` (`1024ₓ`, `⌊ₓ`) for integer JSON fields (`max_tokens`, `max_output_tokens`, `thinkingBudget`, etc.).
  - Use `$t` / `$f` for JSON booleans and `$n` for JSON `null`.
  - Use `⍬:⍬` (`∅`) for empty JSON objects `{}` and `•json "[]"` for empty JSON arrays `[]`.
  - Functions attached to tool records (`"fn":...`) are auto-stripped by `•json⁻`.
- **Custom display via `•mime`** — `Completion` and `Chat` render Markdown directly in notebooks via `•mime`.
- **Watch silent traps**:
  - Digits directly after a letter (`r2`) parse as function application; use underscores (`r_2`).
  - A dfn cannot return an inner dfn closing over locals; use plain state records or `bind_z`/`bind_o`.
  - Use `rec.[k]←v` to set/insert keys on records and `k has_key rec` before indexing optional fields.

# Compact BPL Symbols

Defined in `utils.bpl`, `types.bpl`, `complete.bpl`, and `chat.bpl`:

- **`⍙`** (`chat`) — ambivalent LLM glyph for stateful chat & recursive tool loops (`⍙ "hi"`, `"sonn" ⍙ "hi"`, `c ⍙ "follow up"`)
- **`∆`** (`client`) — ambivalent one-shot stateless LLM call returning text (`∆ "hi"`, `"flash" ∆ "hi"`)
- **`∅`** (`empty_obj`) — empty JSON object `⍬:⍬`
- **`⊕`** (`merge_rec`) — right-biased record merge
- **`·`** (`get_or`) — safe key lookup with default: `["key" default] · rec`
- **`§`** (`Text`) — text part constructor
- **`μ`** (`user`) — user message constructor
- **`ƒ`** (`tool`) — compact tool schema + optional `"fn"` constructor
- **`▣`** (`img`) — image part from URL, data URL, or local file (auto base64-encoded)
- **`Σ`** (`add_usage`) — sum `UsageStats` records

# Notebook Conventions

- All notebooks in `ship/` use the native `bpl` kernelspec (`language: "bpl"`) with pure BPL code cells—no `%%bpl` magic.
- Module name is set via notebook metadata `nbdev.default_exp` (or a `⍝| default_exp <mod>` comment).
- Exported BPL cells are marked via cell metadata `nbdev.export_bpl: "true"` (or a `⍝| export` comment).
- Module loads in notebooks use `•load "../bllm/<mod>.bpl"` (rewritten to `./<mod>.bpl` on export).
- Every module notebook ends with a pure BPL test cell, executed automatically by `ship-test` via `tests/test_bpl_nbs.py`.
