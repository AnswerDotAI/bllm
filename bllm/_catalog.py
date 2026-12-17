"""Export AnswerDotAI FastLLM's routing and model data for native BPL."""
import json
from pathlib import Path


def export_catalog(path):
    from fastllm import types as t, __version__
    from fastllm.acomplete import vendor_mapping

    aliases = dict(t.model_aliases, mimo_flash=t.mimo_flash, mimo_pro=t.mimo_pro)
    groups = {k: getattr(t, k) for k in 'claude_models gpt6s gemini4s gemini_models muses fw_models'.split()}
    models = set(t.model_info_registry)
    models.update((api, m) for m in aliases.values() if (api := t.infer_api_name(m)))
    fields = set(t.modern_llm) | set("""
        max_input_tokens max_output_tokens reasoning_effort_levels supports_web_search
        supports_forced_tool_use supports_vision supports_audio_input supports_video_input
        supports_none_reasoning_effort supports_xhigh_reasoning_effort supports_max_reasoning_effort
    """.split())
    info = {}
    for vendor, model in sorted((v, m) for v, m in models if v in vendor_mapping):
        meta = t.get_model_info(model, vendor)
        info[f'{vendor}/{model}'] = {k: v for k, v in meta.items()
            if k in fields or ('cost' in k and k.endswith(('token', 'tokens', 'cost', '1hr', 'query')))}
    data = dict(version=__version__, vendor_mapping=vendor_mapping, model_aliases=aliases,
                effort_codes=t.effort_codes, modern_llm=t.modern_llm, info=info, **groups)
    # One model per line keeps pricing changes reviewable.
    text = json.dumps(data, sort_keys=True, separators=(',', ':'), default=list, allow_nan=False)
    Path(path).write_text(text.replace('},"', '},\n"') + '\n')
