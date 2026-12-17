# bllm

Unified synchronous LLM client with shared message, tool, and provider formats in native BasedPL (BPL).

`bllm` is a pure native [BasedPL](https://bpl.fast.ai) port of [fastllm](https://github.com/AnswerDotAI/fastllm), providing one simple synchronous interface across Anthropic, OpenAI Responses, OpenAI Chat Completions, Gemini, and OpenAI-compatible vendors (OpenRouter, DeepSeek, Moonshot, Fireworks, Together, Qwen, Meta, Zai, MiMo, MiniMax, and custom endpoints).

Streaming and async are intentionally skipped while `•fetch` is synchronous—keeping the entire library compact, dependency-free beyond `basedpl`, and easy to read. An LLM call is just a glyph: **`⍙`** for stateful chat \+ tool loops, and **`∆`** for one-shot completions.

## Install

```bash
pip install git+https://github.com/AnswerDotAI/bllm.git
```

## Quickstart

Load `bllm.bpl` directly in a BPL notebook (pure BPL kernel) or the `bpl` CLI:

```bpl
[⍙: ∆: chat: ask: ƒ: run_tool: complete: sonn: luna: flash:] ← •load "bllm.bpl"
```

On the [US BPL keyboard](https://bpl.fast.ai/keyboard.html), type **Alt\+7** for `∆` (ask) and **Alt\+Minus**, then **7** for `⍙` (chat). On macOS use Option. You can also type `ask` and `chat` directly.

Or in Python / SolveIt notebooks:

```python
%load_ext bllm
```

### One-shot `∆` (`ask`) &amp; `complete`

`∆` is ambivalent: pass a prompt alone (uses `default_model`) or a model alias / options record on the left:

```bpl
∆ "Translate 'hello' into French. Return only the translation."
"sonn" ∆ "Translate 'hello' into French. Return only the translation."
"openrouter/openai/gpt-6.3-astra" ∆ "What is the capital of France?"
["model":"flash" "system":"Be brief."] ∆ "Why is the sky blue?"

⍝ Full Completion record (renders Markdown via •mime; exposes .text, .tool_calls, .usage, .cost)
r ← ["model":"sonn" "max_tokens":512] complete "Explain APL trains in one sentence."
r.text
```

### Multi-turn LLM chat &amp; automatic tool loops with `⍙`

`⍙` is an ambivalent LLM glyph that starts or continues a conversation, automatically runs any tool calls recursively, and renders replies cleanly via `•mime`. Because BPL functions inside records are stripped by `•json⁻`, each tool carries its schema and BPL `"fn"` in one record:

```bpl
⍝ Multi-turn chat with built-in BPL execution tool
c ← ["model":"sonn" "system":"Use the run tool when helpful." "tools":[run_tool]] ⍙ "Check https://bpl.fast.ai/glyphs/del-diaeresis.html and explain it in one sentence."
c ← c ⍙ "What did we just talk about?"
c.text

⍝ Define a custom tool in one line with ƒ (tool)
weather ← ƒ ["name":"get_weather" "desc":"Get weather for a city" "params":["city":"string"] "fn":{ω.city,": 22C, sunny"}]
c ← ["model":"luna" "tools":[weather]] ⍙ "What's the weather in Paris? Should I bring a jacket?"
c.text
```

### Structured outputs &amp; media

```bpl
[structured: ƒ: μ: InputImage: §: file_data_url:] ← •load "bllm.bpl"

⍝ Structured extraction via forced tool call
person ← ƒ ["name":"person" "desc":"Extract person info" "params":["name":"string" "age":"integer"]]
["model":"luna" "tool":person] structured "Ada Lovelace was 36."

⍝ Multimodal input (URL or local file via pure-BPL base64)
"sonn" ∆ (μ [InputImage (file_data_url "photo.jpg") ; § "List three visible objects."])
```

## Compact BPL Symbols

| Symbol | Alias | Purpose |
|--- |--- |--- |
| `⍙` | `chat` | Ambivalent LLM glyph: stateful chat &amp; recursive tool loop (`⍙ "hi"`, `"sonn" ⍙ "hi"`, `c ⍙ "follow up"`) |
| `∆` | `ask` | Ambivalent one-shot stateless LLM call returning text (`∆ "hi"`, `"flash" ∆ "hi"`) |
| `∅` | `empty_obj` | Empty JSON object `⍬:⍬` (`{}`) |
| `⊕` | `merge_rec` | Right-biased record merge |
| `·` | `get_or` | Safe key lookup with default: `["key" default] · rec` |
| `§` | `Text` | Text content part |
| `μ` | `user` | User message |
| `ƒ` | `tool` | Tool schema \+ optional BPL `"fn"` |
| `Σ` | `add_usage` | Sum `UsageStats` records |

## Modules

| Module | Contents |
|--- |--- |
| `utils` | Compact symbols (`∅`, `⊕`, `·`), record/string helpers, pure-BPL Base64 (`to_base_64`, `file_data_url`), env lookup, error classification, and synchronous `http_post` with retries |
| `types` | Canonical `Msg`/`Part` records (`§`, `μ`, `Thinking`, `ToolUse`, `ToolResult`, media), `ƒ` (`tool`), `run_tool`, `Usage`/`UsageStats` (`Σ`), `Completion` with `•mime` Markdown display, model aliases, effort levels, and pricing |
| `openai_chat` | OpenAI Chat Completions adapter (OpenAI Chat, OpenRouter, DeepSeek, Fireworks, Together, Moonshot, Qwen, Meta, Zai, custom servers) |
| `openai_responses` | OpenAI Responses API adapter (`openai`, `codex`, `previous_response_id`, `web_search_preview`, reasoning summaries) |
| `anthropic` | Anthropic Messages API adapter (`anthropic`, `mimo`, `minimax`, prompt caching `apply_cache_idxs`, thinking token accounting) |
| `gemini` | Google Gemini `generateContent` adapter (search grounding, thought signatures, JSON schema filtering, continuation merging) |
| `complete` | `vendor_mapping`, `api_registry`, `split_vendor`, `resolve_model`, `build_payload`, `cost_of`, `complete`, `default_model`, and `∆` (`ask`) |
| `chat` | `Chat` state record (`•mime` display), `⍙` recursive tool loop, `dumps`, `structured`, and `ResponseState` / `response_input` |

<!-- WARNING: THIS FILE WAS AUTOGENERATED! DO NOT EDIT! -->
