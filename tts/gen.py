"""Runs in GitHub Actions. AI4Bharat Indic-TTS (MIT, FastPitch+HiFiGAN, GitHub release checkpoints) -> tts/out/<id>.wav"""
import json, glob, os, sys
from pathlib import Path
from TTS.utils.synthesizer import Synthesizer
out = Path("tts/out"); out.mkdir(parents=True, exist_ok=True)
lines = json.load(open("tts/lines.json"))
def find(lang, *parts):
    hits = sorted(glob.glob(f"ckpt/{lang}/**/" + "/".join(parts), recursive=True))
    return hits[0] if hits else None
for lang in sorted({L['id'].split('_')[0] for L in lines}):
    am, amc = find(lang, "fastpitch", "best_model.pth"), find(lang, "fastpitch", "config.json")
    vo, voc = find(lang, "hifigan", "best_model.pth"), find(lang, "hifigan", "config.json")
    print(lang, am, amc, vo, voc, flush=True)
    # point config at local speaker files
    cfg = json.load(open(amc)); d = os.path.dirname(am)
    for k in ("speakers_file",):
        if k in cfg: cfg[k] = os.path.join(d, "speakers.pth")
    if "model_args" in cfg and cfg["model_args"].get("speakers_file"):
        cfg["model_args"]["speakers_file"] = os.path.join(d, "speakers.pth")
    json.dump(cfg, open(amc, "w"))
    syn = Synthesizer(tts_checkpoint=am, tts_config_path=amc, vocoder_checkpoint=vo, vocoder_config=voc, use_cuda=False)
    spk = list(syn.tts_model.speaker_manager.name_to_id) if syn.tts_model.speaker_manager else [None]
    print("speakers", spk, flush=True)
    who = "female" if "female" in spk else spk[0]
    for L in lines:
        if not L['id'].startswith(lang + "_"): continue
        wav = syn.tts(L['text'], speaker_name=who)
        syn.save_wav(wav, str(out / f"{L['id']}.wav")); print("ok", L['id'], flush=True)
