import http.server
import socketserver
import json
import os
import urllib.parse
from datetime import datetime

PORT = 8080
DIRECTORY = "/home/user"
SCORES_FILE = "/home/user/scores.json"

def dedupe_and_sort(scores):
    """Ensure each player name is unique, keeping their highest score, sorted descending."""
    by_name = {}
    for item in scores:
        if not isinstance(item, dict):
            continue
        raw_name = str(item.get("name", "")).strip()
        if not raw_name:
            continue
        key = raw_name.lower()
        score = int(item.get("score", 0))
        
        # Calculate milliseconds timestamp
        raw_ts = item.get("ts")
        if raw_ts is None:
            raw_date = item.get("date")
            if raw_date:
                try:
                    raw_ts = int(datetime.fromisoformat(raw_date.replace("Z", "+00:00")).timestamp() * 1000)
                except Exception:
                    raw_ts = int(datetime.utcnow().timestamp() * 1000)
            else:
                raw_ts = int(datetime.utcnow().timestamp() * 1000)
        else:
            raw_ts = int(raw_ts)

        if key not in by_name:
            by_name[key] = {
                "id": item.get("id", len(by_name) + 1),
                "name": raw_name,
                "score": score,
                "mode": item.get("mode", "trippy"),
                "hat": item.get("hat", "no_hat"),
                "date": item.get("date", datetime.utcnow().isoformat() + "Z"),
                "ts": raw_ts
            }
        else:
            if score > by_name[key]["score"]:
                by_name[key]["score"] = score
                by_name[key]["name"] = raw_name
                by_name[key]["mode"] = item.get("mode", by_name[key]["mode"])
                by_name[key]["hat"] = item.get("hat", by_name[key]["hat"])
                by_name[key]["date"] = item.get("date", datetime.utcnow().isoformat() + "Z")
                by_name[key]["ts"] = raw_ts

    sorted_list = sorted(by_name.values(), key=lambda x: (x.get("score", 0), -x.get("ts", 0)), reverse=True)
    # Re-assign clean IDs 1..N based on rank
    for idx, p in enumerate(sorted_list):
        p["id"] = idx + 1
    return sorted_list

def load_scores():
    if os.path.exists(SCORES_FILE):
        try:
            with open(SCORES_FILE, "r") as f:
                data = json.load(f)
                if isinstance(data, list):
                    return dedupe_and_sort(data)
        except Exception as e:
            print(f"Error loading scores: {e}")
    return []

def save_scores(scores):
    try:
        clean = dedupe_and_sort(scores)
        with open(SCORES_FILE, "w") as f:
            json.dump(clean, f, indent=2)
        return clean
    except Exception as e:
        print(f"Error saving scores: {e}")
        return scores

class CustomHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIRECTORY, **kwargs)

    def end_headers(self):
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        super().end_headers()

    def do_OPTIONS(self):
        self.send_response(200)
        self.end_headers()

    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        if parsed.path == "/api/scores":
            scores = load_scores()
            payload = json.dumps({
                "status": "success",
                "scores": scores,
                "players": scores
            }).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(payload)))
            self.end_headers()
            self.wfile.write(payload)
            return

        super().do_GET()

    def do_POST(self):
        parsed = urllib.parse.urlparse(self.path)
        if parsed.path == "/api/scores":
            content_len = int(self.headers.get("Content-Length", 0))
            body = self.rfile.read(content_len)
            try:
                data = json.loads(body.decode("utf-8"))
            except Exception:
                data = {}

            name = str(data.get("name", "Nate")).strip()
            if not name:
                name = "Nate"
            if len(name) > 20:
                name = name[:20]

            score = int(data.get("score", 0))
            mode = str(data.get("mode", "trippy"))
            hat = str(data.get("hat", "no_hat"))
            now_ts = int(datetime.utcnow().timestamp() * 1000)
            now_iso = datetime.utcnow().isoformat() + "Z"

            scores = load_scores()
            key = name.lower()

            player_found = False
            for p in scores:
                if p.get("name", "").lower() == key:
                    # Save the HIGHEST score for this player
                    if score > p.get("score", 0):
                        p["score"] = score
                        p["date"] = now_iso
                        p["ts"] = now_ts
                        p["mode"] = mode
                        p["hat"] = hat
                    # Keep existing casing or update if provided
                    p["name"] = name
                    player_found = True
                    break

            if not player_found:
                scores.append({
                    "id": len(scores) + 1,
                    "name": name,
                    "score": score,
                    "mode": mode,
                    "hat": hat,
                    "date": now_iso,
                    "ts": now_ts
                })

            scores = save_scores(scores)

            # Find player rank based on highest scores (0-indexed for Flappy Lilly compatibility, rank1 for 1-indexed)
            rank1 = 1
            matched_player = None
            for idx, p in enumerate(scores):
                if p.get("name", "").lower() == key:
                    rank1 = idx + 1
                    matched_player = p
                    break
            rank0 = rank1 - 1

            resp_data = {
                "status": "success",
                "message": f"Score saved! #{rank1} on the board",
                "rank": rank0,
                "rank1": rank1,
                "player": matched_player,
                "scores": scores,
                "players": scores,
                "lb": {
                    "ok": True,
                    "detail": f"live lounge synced (#{rank1})"
                }
            }
            payload = json.dumps(resp_data).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(payload)))
            self.end_headers()
            self.wfile.write(payload)
            return

        self.send_response(404)
        self.end_headers()

if __name__ == "__main__":
    load_scores()
    with socketserver.TCPServer(("0.0.0.0", PORT), CustomHandler) as httpd:
        print(f"Flappy Nate Server with Flappy Lilly Style Leaderboard listening on port {PORT}...")
        httpd.serve_forever()
