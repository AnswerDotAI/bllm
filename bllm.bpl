⍝ Top-level entry point for `•load "bllm/bllm.bpl"` or `•load "bllm.bpl"`.

_m ← •load "./bllm/bllm.bpl"

[utils: types: openai_chat: openai_responses: anthropic: gemini: complete_mod: chat_mod:] ← _m
[∅: empty_obj: empty_arr: ⊕: merge_rec: ·: get_or: has_key: drop_keys: pick_path: to_base_64: parse_data_url: url_mime: file_data_url: env_get: get_api_key: http_post:] ← _m
[FinishReason: Text: §: Thinking: Refusal: ToolUse: ToolResult: InputImage: img: ▣: InputAudio: InputVideo: InputFile: Msg: user: μ: assistant: tool_msg: mk_msg: mk_msgs: mk_tool_res_msg: msg_to_dict: dict_to_msg: tool: ƒ: fn_schema: run_tool: Usage: UsageStats: usage_from_comp: add_usage: Σ: fmt_usage: text_of: thinking_of: tool_calls_of: user_tools: response_id_of: Completion:] ← _m
[haik_45: haik: haik_55: sonn_45: sonn_46: sonn_5: sonn: sonn_55: opus_46: opus_48: opus_5: opus: opus_55: fable: claude_models: gpt_55: codex_53_spark: astra: sol: terra: luna: gpt_6s: flashlite: flash: hydrogen: neon: carbon: gemini_4s: gemini_models: muse_contrib: muse_ember: muse: muse_wonder: muses: qwen: minimax: kimi: glmflash: glm: dsflash: fw_models: mimo_flash: mimo_pro: model_aliases: infer_api_name: effort_codes: effort_code: effort_levels: resolve_effort: effort_kwargs: register_model_info: get_model_info: get_model_pricing:] ← _m
[vendor_mapping: api_registry: register_api: split_vendor: resolve_model: resolve_target: mk_client: build_payload: mk_completion: cost_of: default_model: complete: client: ∆: ✧:] ← _m
[Chat: chat: ⍙: ✦: dumps: structured: ResponseState: response_input: response_usage: state_to_dict: dict_to_state: sync_raw_call_ids:] ← _m
