# bllm

Unified synchronous LLM client with shared message, tool, and provider formats in native BasedPL (BPL).

`bllm` is a pure native [BasedPL](https://bpl.fast.ai) port of [fastllm](https://github.com/AnswerDotAI/fastllm), providing one simple synchronous interface across Anthropic, OpenAI Responses, OpenAI Chat Completions, Gemini, and OpenAI-compatible vendors (OpenRouter, DeepSeek, Moonshot, Fireworks, Together, Qwen, Meta, Zai, MiMo, MiniMax, and custom endpoints).

Streaming and async are intentionally skipped while `•fetch` is synchronous—keeping the entire library compact, dependency-free beyond `basedpl`, and easy to read.

## Install

```bash
pip install git+https://github.com/AnswerDotAI/bllm.git
```

## Quickstart

In SolveIt or Jupyter, load the extension once (registers `%%bpl` and binds `bllm`):

```python
%load_ext bllm
```

Or load `bllm.bpl` directly in the `bpl` CLI or BPL kernel:

```bpl
[ask: complete: Chat: ▷: ƒ: run_tool: sonn: luna: flash:] ← •load "bllm.bpl"
```

### One-shot `ask` &amp; `complete`

Pass a model name (or short alias like `"sonn"`, `"luna"`, `"flash"`, `"openrouter/openai/gpt-6.3-astra"`) or an options record on the left, and a prompt or message list on the right:

```bpl
%%bpl
[ask: complete: sonn: luna: flash:] ← bllm

"sonn" ask "Translate 'hello' into French. Return only the translation."
"openrouter/openai/gpt-6.3-astra" ask "What is the capital of France?"
["model":"flash" "system":"Be brief."] ask "Why is the sky blue?"

⍝ Full Completion record (renders Markdown via •mime; exposes .text, .tool_calls, .usage, .cost)
r ← ["model":"sonn" "max_tokens":512] complete "Explain APL trains in one sentence."
r.text
```

### Multi-turn `Chat` &amp; automatic tool loops

Because BPL functions inside records are automatically stripped by `•json⁻`, each tool carries its schema and BPL `"fn"` in one record—no separate namespace dict needed. `bllm` ships with `run_tool` (which executes BPL code and fetches the web via `•fetch`):

```bpl
%%bpl
[Chat: ▷: ƒ: run_tool:] ← bllm

⍝ Multi-turn chat with built-in BPL execution tool
c ← Chat ["model":"sonn" "system":"Use the run tool when helpful." "tools":[run_tool]]
c ← c ▷ "Check https://bpl.fast.ai/glyphs/del-diaeresis.html and explain it in one sentence."
c ← c ▷ "What did we just talk about?"
c.text

⍝ Define a custom tool in one line with ƒ (tool)
weather ← ƒ ["name":"get_weather" "desc":"Get weather for a city" "params":["city":"string"] "fn":{ω.city,": 22C, sunny"}]
c ← Chat ["model":"luna" "tools":[weather]]
c ← c ▷ "What's the weather in Paris? Should I bring a jacket?"
c.text
```

### Structured outputs &amp; media

```bpl
%%bpl
[structured: ƒ: complete: μ: InputImage: §: file_data_url:] ← bllm

⍝ Structured extraction via forced tool call
person ← ƒ ["name":"person" "desc":"Extract person info" "params":["name":"string" "age":"integer"]]
["model":"luna" "tool":person] structured "Ada Lovelace was 36."

⍝ Multimodal input (URL or local file via pure-BPL base64)
"sonn" ask (μ [InputImage (file_data_url "photo.jpg") ; § "List three visible objects."])
```

## Compact BPL Symbols

Every symbol also has a readable ASCII alias:

| Symbol | Alias | Purpose |
|--- |--- |--- |
| `∅` | `empty_obj` | Empty JSON object `⍬:⍬` (`{}`) |
| `⊕` | `merge_rec` | Right-biased record merge |
| `·` | `get_or` | Safe key lookup with default: `["key" default] · rec` |
| `§` | `Text` | Text content part |
| `μ` | `user` | User message |
| `ƒ` | `tool` | Tool schema \+ optional BPL `"fn"` |
| `Σ` | `add_usage` | Sum `UsageStats` records |
| `▷` | `chat` | Send a prompt to `Chat` and run the recursive tool loop |

## Modules

| Module | Contents |
|--- |--- |
| `utils` | Compact symbols (`∅`, `⊕`, `·`), record/string helpers, pure-BPL Base64 (`to_base_64`, `file_data_url`), env lookup, error classification, and synchronous `http_post` with retries |
| `types` | Canonical `Msg`/`Part` records (`§`, `μ`, `Thinking`, `ToolUse`, `ToolResult`, media), `ƒ` (`tool`), `run_tool`, `Usage`/`UsageStats` (`Σ`), `Completion` with `•mime` Markdown display, model aliases, effort levels, and pricing |
| `openai_chat` | OpenAI Chat Completions adapter (OpenAI Chat, OpenRouter, DeepSeek, Fireworks, Together, Moonshot, Qwen, Meta, Zai, custom servers) |
| `openai_responses` | OpenAI Responses API adapter (`openai`, `codex`, `previous_response_id`, `web_search_preview`, reasoning summaries) |
| `anthropic` | Anthropic Messages API adapter (`anthropic`, `mimo`, `minimax`, prompt caching `apply_cache_idxs`, thinking token accounting) |
| `gemini` | Google Gemini `generateContent` adapter (search grounding, thought signatures, JSON schema filtering, continuation merging) |
| `complete` | `vendor_mapping`, `api_registry`, `split_vendor`, `resolve_model`, `build_payload`, `cost_of`, `complete`, and `ask` |
| `chat` | `Chat` state record (`•mime` display), `▷` (`chat`) recursive tool loop, `dumps`, `structured`, and `ResponseState` / `response_input` |

<!-- WARNING: THIS FILE WAS AUTOGENERATED! DO NOT EDIT! -->
