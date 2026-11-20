"""Local web UI for the YouTube chat agent: python server.py, then open http://127.0.0.1:8000"""
import json
import urllib.parse
import urllib.request
import webbrowser
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

import agent
from fetch import get_video_id

PORT = 8000
PAGE = Path(__file__).with_name("web") / "index.html"


def video_info(url):
    video_id = get_video_id(url)
    info = {"id": video_id, "title": video_id, "author": "",
            "thumbnail": f"https://i.ytimg.com/vi/{video_id}/hqdefault.jpg"}
    try:  # title and channel are nice to have; the transcript is what matters
        oembed = "https://www.youtube.com/oembed?format=json&url=" + urllib.parse.quote(
            f"https://www.youtube.com/watch?v={video_id}")
        with urllib.request.urlopen(oembed, timeout=5) as r:
            data = json.load(r)
        info.update(title=data.get("title", video_id), author=data.get("author_name", ""))
    except Exception:
        pass
    return info


class Handler(BaseHTTPRequestHandler):
    def send_json(self, status, body):
        data = json.dumps(body).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        if self.path not in ("/", "/index.html"):
            return self.send_error(404)
        data = PAGE.read_bytes()
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_POST(self):
        try:
            body = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))) or b"{}")
            if self.path == "/api/load":
                url = str(body.get("url", ""))
                info = video_info(url)
                info.update(agent.load_video(url))
                return self.send_json(200, info)
            if self.path == "/api/chat":
                message = str(body.get("message", "")).strip()
                if not message:
                    return self.send_json(400, {"error": "Type a question first."})
                if agent.collection is None:
                    return self.send_json(400, {"error": "Load a video first."})
                return self.send_json(200, {"reply": agent.chat(message)})
            self.send_error(404)
        except Exception as e:
            # transcript missing, bad link, Groq down: show the reason in the page
            self.send_json(400, {"error": str(e) or e.__class__.__name__})


if __name__ == "__main__":
    # 127.0.0.1 only: the page spends your Groq key, so keep it off the network
    server = HTTPServer(("127.0.0.1", PORT), Handler)
    print(f"Open http://127.0.0.1:{PORT}  (Ctrl+C to stop)")
    webbrowser.open(f"http://127.0.0.1:{PORT}")
    server.serve_forever()
