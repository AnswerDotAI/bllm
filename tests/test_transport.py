"""Exercise real BPL and curl against a stalled response, without an API key."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import subprocess
import sys
from threading import Event, Thread


def test_timeout_and_recovery():
    release = Event()
    requests = []

    class Handler(BaseHTTPRequestHandler):
        def do_POST(self):
            requests.append(self.rfile.read(int(self.headers['Content-Length'])))
            self.send_response(200)
            self.end_headers()
            if len(requests) == 1:
                release.wait(5)
                return
            self.wfile.write(b'{"choices":[{"message":{"role":"assistant","content":"ok"},"finish_reason":"stop"}]}')

    with ThreadingHTTPServer(('127.0.0.1', 0), Handler) as server:
        Thread(target=server.serve_forever, daemon=True).start()
        code = f'''
[✧: ∆: astra:] ← •load "./bllm/bllm.bpl"
opts ← ["model":astra "api_name":"openai_chat" "api_key":"dummy" "base_url":"http://127.0.0.1:{server.server_port}" "timeout":0.25]
caught ← {{"HTTP_TIMEOUT"::$t ◇ opts ∆ "slow" ◇ $f}} 0
caught ∧ ("ok"≡(opts ✧ "next"))
'''
        try:
            r = subprocess.run([sys.executable, '-m', 'bllm', '-e', code], capture_output=True, text=True, timeout=15)
            assert r.returncode == 0 and r.stdout.strip() == '$t', r.stderr
            assert len(requests) == 2 and all(b'"timeout"' not in body for body in requests)
        finally:
            release.set()
            server.shutdown()
