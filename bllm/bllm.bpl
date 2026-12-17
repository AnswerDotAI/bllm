⍝ Unified synchronous LLM client with shared message and tool formats in native BasedPL (BPL).

chat_mod ← •load "./chat.bpl"
complete_mod ← chat_mod.complete_mod
[utils: types: openai_chat: openai_responses:] ← complete_mod

⍝ Utilities & compact record symbols
[∅: empty_obj: empty_arr: ⊕: merge_rec: ·: get_or: has_key: drop_keys: pick_path: to_base_64: parse_data_url: url_mime: file_data_url: env_get: get_api_key: http_post:] ← utils

⍝ Canonical parts, messages, tools, usage, completion, and model aliases
[FinishReason: Text: §: Thinking: Refusal: ToolUse: ToolResult: InputImage: img: ▣: InputAudio: InputVideo: InputFile: Msg: user: μ: assistant: tool_msg: mk_msg: mk_msgs: mk_tool_res_msg: msg_to_dict: dict_to_msg: tool: ƒ: fn_schema: run_tool: Usage: UsageStats: usage_from_comp: add_usage: Σ: fmt_usage: text_of: thinking_of: tool_calls_of: user_tools: response_id_of: Completion:] ← types
[gpt_55: codex_53_spark: astra: sol: terra: luna: gpt_6s: muse_contrib: muse_ember: muse: muse_wonder: muses: qwen: minimax: kimi: glmflash: glm: dsflash: fw_models: model_aliases: infer_api_name: effort_codes: effort_code: effort_levels: resolve_effort: effort_kwargs: register_model_info: get_model_info: get_model_pricing:] ← types

⍝ Unified completion, routing, and one-shot ✧ (client)
[vendor_mapping: api_registry: register_api: split_vendor: resolve_model: resolve_target: mk_client: build_payload: mk_completion: cost_of: default_model: complete: client:] ← complete_mod

⍝ Multi-turn ∆ glyph, Chat state record, structured outputs, and ResponseState
[Chat: chat: ∆: dumps: structured: ResponseState: response_input: response_usage: state_to_dict: dict_to_state: sync_raw_call_ids:] ← chat_mod

⍝ Compatibility with notebooks using the original glyphs
✧ ← client
✦ ← ∆
