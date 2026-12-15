"""Runs in GitHub Actions. ElevenLabs (Harsh's paid account, key in repo secret ELEVENLABS_API_KEY) -> tts/out11/<id>.mp3
Voice: env VOICE_ID if set, else the first Indian-accent female voice in the account/library list."""
import json, os, sys, urllib.request, urllib.error
K = os.environ["ELEVENLABS_API_KEY"]
def call(url, body=None):
    req = urllib.request.Request(url, data=json.dumps(body).encode() if body else None,
                                 headers={"xi-api-key": K, "Content-Type": "application/json"})
    try:
        return urllib.request.urlopen(req, timeout=120).read()
    except urllib.error.HTTPError as e:
        print("HTTP", e.code, url, e.read()[:600], flush=True); raise
voices = json.loads(call("https://api.elevenlabs.io/v1/voices"))["voices"]
for v in voices:
    print("voice", v["voice_id"], v["name"], v.get("labels"), flush=True)
want = os.environ.get("VOICE_NAME") or "Riya"
vid = os.environ.get("VOICE_ID") or next((v["voice_id"] for v in voices if want.lower() in v["name"].lower()), None)
if False: next(
    (v["voice_id"] for v in voices if "indian" in json.dumps(v.get("labels", {})).lower()
     and "female" in json.dumps(v.get("labels", {})).lower()), None)
if not vid:
    sh = json.loads(call(f"https://api.elevenlabs.io/v1/shared-voices?accent=indian&gender=female&page_size=30&search={want}"))["voices"]
    for v in sh: print("shared", v["voice_id"], v["name"], v.get("descriptive"), v.get("use_case"), flush=True)
    pick = next((v for v in sh if v["name"].startswith(want)), sh[0])
    # shared library voices must be added to the account before use
    call(f"https://api.elevenlabs.io/v1/voices/add/{pick['public_owner_id']}/{pick['voice_id']}", {"new_name": "Brve " + pick["name"].split(" ")[0]})
    vid = pick["voice_id"]
print("using", vid, flush=True)
out = "tts/out11"; os.makedirs(out, exist_ok=True)
for L in json.load(open("tts/lines.json")):
    audio = call(f"https://api.elevenlabs.io/v1/text-to-speech/{vid}?output_format=mp3_44100_128",
                 {"text": L["text"], "model_id": os.environ.get("MODEL", "eleven_v3"),
                  "voice_settings": {"stability": 0.5, "similarity_boost": 0.8, "style": 0.35}})
    open(f"{out}/{L['id']}.mp3", "wb").write(audio); print("ok", L["id"], flush=True)
