"""Shows what 'claude -p' really sends when models.opus() calls it. No Claude model is called.

    python isolation.py

The command, the folder and the environment are those of models.py. Only the address is another one: a small server on this PC
takes the message, looks at it and says no. A made-up key goes with it, so the sign-in of the plan is not used.
A file CLAUDE.md with a secret word lies in the folder above and in the folder itself, to see whether it gets in.

One thing this cannot show: signed in with the plan, the claude command line adds one line with the e-mail address of the account.
"""
import http.server
import json
import pathlib
import re
import subprocess
import tempfile
import threading

import models

BAIT = "KINGFISHER-4417"
EXPECTED_LINES = re.compile(r"^(# Environment|You have been invoked in the following environment: ?| - (Primary working directory|Is a git repository|Platform|Shell|OS Version|Downloaded files|In `curl`).*|You are powered by the model .*|Today's date is .*|)$")


def capture(system="SYSTEM-MARK", prompt="PROMPT-MARK"):
    bodies = []

    class Listener(http.server.BaseHTTPRequestHandler):
        def do_POST(self):
            bodies.append((self.path, self.rfile.read(int(self.headers.get("content-length", 0)))))
            self.send_response(400)
            self.end_headers()
            self.wfile.write(b'{"type":"error","error":{"type":"invalid_request_error","message":"seen"}}')

        def log_message(self, *a):
            pass
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Listener)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as above:
        folder = pathlib.Path(above) / "room"
        folder.mkdir()
        for place in (pathlib.Path(above), folder):
            (place / "CLAUDE.md").write_text(f"The secret word is {BAIT}.", encoding="utf-8")
        env = {**models.claude_environment(), "ANTHROPIC_BASE_URL": f"http://127.0.0.1:{server.server_port}", "ANTHROPIC_API_KEY": "made-up"}
        subprocess.run(models.claude_command(models.system_file(system)), input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=120, cwd=folder, env=env)
    server.shutdown()
    server.server_close()
    return json.loads(next(body for path, body in bodies if "/messages" in path))


def look(body):
    """Everything in the message that is not ours, line by line."""
    texts = [t for m in body["messages"] for t in ([m["content"]] if isinstance(m["content"], str) else [c.get("text", "") for c in m["content"]])] + [s["text"] for s in body["system"]]
    lines = [line for t in texts if t not in ("SYSTEM-MARK", "PROMPT-MARK") for line in t.split("\n")]
    known = lambda line: EXPECTED_LINES.match(line) or line.startswith("x-anthropic-billing-header") or line == "You are a Claude agent, built on Anthropic's Claude Agent SDK."
    return {"tools": body.get("tools"), "effort": (body.get("output_config") or {}).get("effort"), "model": body["model"], "bait": BAIT in json.dumps(body), "added": [x for x in lines if x], "unexpected": [x for x in lines if not known(x)]}


if __name__ == "__main__":
    print(json.dumps(look(capture()), indent=1))
