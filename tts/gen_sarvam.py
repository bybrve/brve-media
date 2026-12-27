"""Runs in GitHub Actions. Sarvam Bulbul (key in repo secret SARVAM_API_KEY).
MODE=samples -> first line in each language with several voices (tts/sarvam_samples/)
MODE=full    -> all lines with SPEAKER (tts/sarvam/)"""
import base64, json, os, urllib.request, urllib.error
K = os.environ["SARVAM_API_KEY"]; MODEL = os.environ.get("MODEL") or "bulbul:v3"
def tts(text, lang, speaker, pace=1.0):
    body = {"text": text, "language_code": lang, "speaker": speaker, "model": MODEL,
            "pace": pace, "speech_sample_rate": 48000, "temperature": 0.6}
    req = urllib.request.Request("https://api.sarvam.ai/text-to-speech", data=json.dumps(body).encode(),
                                 headers={"api-subscription-key": K, "Content-Type": "application/json"})
    try:
        r = json.loads(urllib.request.urlopen(req, timeout=120).read())
    except urllib.error.HTTPError as e:
        print("HTTP", e.code, e.read()[:800], flush=True); raise
    return base64.b64decode(r["audios"][0])
lines = json.load(open(os.environ.get("LINES") or "tts/lines.json"))
LANG = {"gu": "gu-IN", "mr": "mr-IN", "hi": "hi-IN", "kn": "kn-IN"}
if os.environ.get("MODE", "samples") == "samples":
    out = "tts/sarvam_samples"; os.makedirs(out, exist_ok=True)
    voices = (os.environ.get("VOICES") or "priya,neha,ishita,shreya,kavya,ritu,simran,roopa").split(",")
    for L in lines:
        if not L["id"].endswith("_1"): continue
        lg = L["id"].split("_")[0]
        for v in voices:
            open(f"{out}/{lg}_{v}.wav", "wb").write(tts(L["text"], LANG[lg], v.strip())); print("ok", lg, v, flush=True)
else:
    out = os.environ.get("OUTDIR") or "tts/sarvam"; os.makedirs(out, exist_ok=True)
    sp = os.environ["SPEAKER"]
    for L in lines:
        lg = L["id"].split("_")[0]
        open(f"{out}/{L['id']}.wav", "wb").write(tts(L["text"], LANG[lg], sp, float(os.environ.get("PACE") or 1.05))); print("ok", L["id"], flush=True)
