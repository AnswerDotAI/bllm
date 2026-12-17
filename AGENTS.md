# Project

- Native synchronous BasedPL (BPL) client for OpenAI Responses and Chat Completions, with only `basedpl` required at runtime.
- Streaming and async are intentionally skipped while `•fetch` is synchronous.
- Edit the native BPL notebooks in `ship/` and export them with `ship-export`.
- Use `∆` for stateful chat and recursive tool loops, `✧` for one-shot completions, and `ƒ` for tools.
- Maintain vendor mappings, aliases, and model metadata directly in `bllm/catalog.json`.
- `python -m bllm` launches native BPL with a session-local curl directory for deadlines. Keep HTTP and model logic in the BPL notebooks.
- Run `ship-prepare` (`ship-export`, `ship-test`, `ship-clean`) before pushing.

# BPL Craft

- **Compact, readable BPL** — follow `https://bpl.fast.ai/style.html` and `https://bpl.fast.ai/composition.html`: prefer tacit trains (`f g`, `f g h`, `⊢.field`, `a f`, `f↢a`, `f↣#`), `⍚` (agenda), `⊘` (valences), `⍥` (over), `⍨` (commute/self), `¨` (each), `/` (reduce), `⁝` (tricolon), `ˢ` (tight enclose), and `⍬:⍬` (empty record).
- **No `.py` / `.np` escape hatches** — stay 100% in native BPL (`•fetch`, `•json`/`•json⁻`, `•host`, `•r`, `•replace`, `•ucs`, `•c`, `•uuid`, `•time`, `•delay`, `•nget`, `•mime`, `•signal` / `::`).
- **JSON type precision**:
  - Use `ₓ` (`1024ₓ`, `⌊ₓ`) for integer JSON fields (`max_tokens`, `max_output_tokens`, etc.).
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

- **`∆`** (`chat`) — ambivalent LLM glyph for stateful chat & recursive tool loops (`∆ "hi"`, `"astra" ∆ "hi"`, `c ∆ "follow up"`)
- **`✧`** (`client`) — ambivalent one-shot stateless LLM call returning text (`✧ "hi"`, `"luna" ✧ "hi"`)
- **`∅`** (`empty_obj`) — empty JSON object `⍬:⍬`
- **`⊕`** (`merge_rec`) — right-biased record merge
- **`·`** (`get_or`) — safe key lookup with default: `["key" default] · rec`
- **`§`** (`Text`) — text part constructor
- **`μ`** (`user`) — user message constructor
- **`ƒ`** (`tool`) — compact tool schema + optional `"fn"` constructor
- **`▣`** (`img`) — image part from URL, data URL, or local file (auto base64-encoded)
- **`Σ`** (`add_usage`) — sum `UsageStats` records

# Notebook Conventions

- All notebooks in `ship/` use the native `bpl` kernelspec (`language: "bpl"`) with pure BPL code cells.
- Module name is set via notebook metadata `nbdev.default_exp` (or a `⍝| default_exp <mod>` comment).
- Exported BPL cells are marked via cell metadata `nbdev.export_bpl: "true"` (or a `⍝| export` comment).
- Module loads in notebooks use `•load "../bllm/<mod>.bpl"` (rewritten to `./<mod>.bpl` on export).
- Every module notebook ends with a pure BPL test cell, executed automatically by `ship-test` via `tests/test_bpl_nbs.py`.
