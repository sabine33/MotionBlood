#!/usr/bin/env python3
"""Generate the 30s MotionBlood intro voiceover with Speechify (Carter, simba-3.5)."""
import base64, json, os, time, urllib.request, urllib.error

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "assets", "voice")
VOICE = os.environ.get("SPEECHIFY_VOICE", "carter")
MODEL = "simba-3.5"

def load_key():
    key = os.environ.get("SPEECHIFY_API_KEY")
    if key:
        return key.strip()
    for cand in [os.path.expanduser("~/.env"),
                 os.path.expanduser("~/personal/entangled-bits-database/.env.speechify")]:
        if os.path.exists(cand):
            for line in open(cand, encoding="utf-8"):
                line = line.strip()
                if line.startswith("SPEECHIFY_API_KEY="):
                    return line.split("=", 1)[1].strip().strip('"').strip("'")
    raise SystemExit("SPEECHIFY_API_KEY not found in env or ~/.env")

KEY = load_key()
API = "https://api.speechify.ai/v1/audio/speech"

def synth(text):
    body = json.dumps({
        "input": text, "voice_id": VOICE, "audio_format": "mp3",
        "model": MODEL, "language": "en-US",
    }).encode()
    req = urllib.request.Request(API, data=body, method="POST",
        headers={"Authorization": f"Bearer {KEY}", "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=180) as r:
        return base64.b64decode(json.loads(r.read())["audio_data"])

def main():
    os.makedirs(OUT, exist_ok=True)
    script = json.load(open(os.path.join(ROOT, "narration.json")))
    for sid, text in script.items():
        path = os.path.join(OUT, sid + ".mp3")
        if os.path.exists(path) and os.path.getsize(path) > 2000:
            print("cached", path); continue
        for attempt in range(3):
            try:
                data = synth(text)
                open(path, "wb").write(data)
                print("ok", path, len(data)); break
            except urllib.error.HTTPError as e:
                print("HTTP", e.code, e.read()[:200], flush=True); time.sleep(8)
            except Exception as e:
                print("ERR", e, flush=True); time.sleep(8)
        time.sleep(0.5)

if __name__ == "__main__":
    main()
