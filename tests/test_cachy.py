"""Cross-check native BPL recordings with PyCachy's own reader and writer."""
import os, subprocess
import httpx
from cachy.core import _cache, _key, _write_cache


def test_cachy(tmp_path):
    path = tmp_path / 'cachy.jsonl'
    url = 'https://example.invalid/test'
    body = dict(z='∆ 🍎', a=[2, True], prompt_cache_key='random')
    key = _key(httpx.Request('POST', url, json=body, headers={'Accept': '*/*'}))
    code = f'''u ← •load "./bllm/utils.bpl"
body ← ["prompt_cache_key":"different" "a":[2ₓ $t] "z":"∆ 🍎"]
mock ← {{["body":["answer":"Mars"]]}}
post ← {{u.http_post ["{url}" u.∅ body ["cachy":ω "cachy_file":"{path}" "fetch_fn":mock]]}}
'''
    def run(expr, ci=''):
        return subprocess.check_output(['bpl', '-e', code+expr], env=dict(os.environ, CI=ci), text=True).strip()

    assert run('{"CACHE_MISS"::$t ◇ post "record" ◇ $f} 0', 'true') == '$t'
    assert run('(post "record").answer') == '"Mars"'
    assert _cache(key, path)['response'] == '{"answer":"Mars"}'
    _write_cache(key, '{"answer":"Venus"}', path, {})
    assert run('(post "record").answer') == '"Venus"'
    assert run('(post "replay").answer') == '"Venus"'
