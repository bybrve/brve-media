"""Runs in GitHub Actions (internet). Indic Parler-TTS (ai4bharat, Apache-2.0) -> tts/out/<id>.wav"""
import json, sys
from pathlib import Path
import torch, soundfile as sf
from parler_tts import ParlerTTSForConditionalGeneration
from transformers import AutoTokenizer
torch.manual_seed(7)
M = "ai4bharat/indic-parler-tts"
model = ParlerTTSForConditionalGeneration.from_pretrained(M)
tok = AutoTokenizer.from_pretrained(M)
dtok = AutoTokenizer.from_pretrained(model.config.text_encoder._name_or_path)
out = Path("tts/out"); out.mkdir(parents=True, exist_ok=True)
for L in json.load(open("tts/lines.json")):
    p = out / f"{L['id']}.wav"
    if p.exists():
        continue
    desc = (f"{L['speaker']} speaks in a warm, expressive and cheerful tone at a moderately fast pace, "
            "like an Instagram storyteller. The recording is very clear and close-sounding with no background noise.")
    g = model.generate(input_ids=dtok(desc, return_tensors="pt").input_ids,
                       prompt_input_ids=tok(L["text"], return_tensors="pt").input_ids)
    sf.write(p, g.cpu().numpy().squeeze(), model.config.sampling_rate)
    print("ok", p, flush=True)
