# Project

- Native BasedPL (BPL) synchronous port of [fastllm](https://github.com/AnswerDotAI/fastllm) (`fastship` + `%%bpl` magic cells exported to `.bpl` modules) with zero runtime dependencies beyond `basedpl`.
- Streaming and async are intentionally skipped while `•fetch` is synchronous.
- Library notebooks live in `ship/` (`00_utils.ipynb` through `07_chat.ipynb`, plus `index.ipynb`).
- Keep the interface as simple as possible: one-shot `ask` / `complete`, functional `Chat` state records with `▷` (`chat`), and compact tool definitions via `ƒ` (`tool`).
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

Defined in `utils.bpl`, `types.bpl`, `complete.bpl`, and `chat.bpl` (every symbol has a readable ASCII alias):

- **`∅`** (`empty_obj`) — empty JSON object `⍬:⍬`
- **`⊕`** (`merge_rec`) — right-biased record merge
- **`·`** (`get_or`) — safe key lookup with default: `["key" default] · rec`
- **`§`** (`Text`) — text part constructor
- **`μ`** (`user`) — user message constructor
- **`ƒ`** (`tool`) — compact tool schema + optional `"fn"` constructor
- **`Σ`** (`add_usage`) — sum `UsageStats` records
- **`▷`** (`chat`) — send a message to a `Chat` (or model/options) and run the tool loop

# Notebook Conventions

- Module notebooks start with `#| default_exp <mod>` and a `#| hide` cell calling `register_magic(get_ipython())`.
- Exported BPL cells use `#| export_bpl` followed by `%%bpl`.
- Module loads in notebooks use `•load "../bllm/<mod>.bpl"` (rewritten to `./<mod>.bpl` on export).
- Every module notebook ends with `%%bpl` tests verifying its exported API offline.
