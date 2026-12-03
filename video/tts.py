"""Voce provvisoria della VSL e tempi di ogni frase.

Uso:  python tts.py <cartella_modello_coqui> <cartella_output> [script.json]
Genera <output>/voce.wav e <output>/cues.json (inizio e fine di ogni frase),
che render.js usa per sincronizzare grafiche e sottotitoli.
Quando c'è la voce vera, cues.json va rifatto sui tempi della registrazione.
"""
import json
import sys
import unicodedata
import wave
from pathlib import Path

import numpy as np
import torch
from TTS.api import TTS

HERE = Path(__file__).resolve().parent
model_dir, out = Path(sys.argv[1]), Path(sys.argv[2])
out.mkdir(parents=True, exist_ok=True)

LEAD_IN = 1.2      # secondi di grafica prima della prima frase
GAP_SENT = 0.25    # pausa tra frasi
GAP_SEG = 0.55     # pausa tra segmenti
SPEED = 0.72       # length_scale del modello: sotto 1 parla più veloce
TAIL = 3.2         # chiusura dopo l'ultima frase

script = json.loads(Path(sys.argv[3] if len(sys.argv) > 3 else HERE / "script.json").read_text(encoding="utf-8"))
# lo script può cambiare i tempi: {"timing": {"lead_in": 0.6, "tail": 2.5, ...}}
tm = script.get("timing", {})
LEAD_IN, GAP_SENT, GAP_SEG, TAIL = tm.get("lead_in", LEAD_IN), tm.get("gap_sent", GAP_SENT), tm.get("gap_seg", GAP_SEG), tm.get("tail", TAIL)
tts = TTS(model_path=str(model_dir / "model_file.pth"), config_path=str(model_dir / "config.json"), progress_bar=False)
sr = tts.synthesizer.output_sample_rate
tts.synthesizer.tts_model.length_scale = SPEED

def ascii_it(s):
    """Il modello conosce solo lettere senza accento: è -> e, perché -> perche."""
    s = s.replace("…", ",").replace("’", "'")
    return "".join(ch for ch in unicodedata.normalize("NFD", s) if not unicodedata.combining(ch))

def trim(x, thr=0.012, pad=0.04):
    idx = np.where(np.abs(x) > thr)[0]
    if not len(idx):
        return x
    p = int(pad * sr)
    return x[max(0, idx[0] - p): idx[-1] + p]

chunks, cues, t = [np.zeros(int(LEAD_IN * sr), dtype=np.float32)], [], LEAD_IN
for si, seg in enumerate(script["segments"]):
    if si:
        chunks.append(np.zeros(int(GAP_SEG * sr), dtype=np.float32)); t += GAP_SEG
    for k, s in enumerate(seg["sentences"]):
        if k:
            chunks.append(np.zeros(int(GAP_SENT * sr), dtype=np.float32)); t += GAP_SENT
        torch.manual_seed(7)
        wav = trim(np.asarray(tts.tts(ascii_it(s.get("say", s["text"]))), dtype=np.float32))
        dur = len(wav) / sr
        cues.append({"seg": seg["id"], "i": k, "text": s["text"], "start": round(t, 3), "end": round(t + dur, 3)})
        chunks.append(wav); t += dur
        print(f"{t:6.2f}s  {seg['id']}[{k}]  {dur:.2f}s")
chunks.append(np.zeros(int(TAIL * sr), dtype=np.float32)); t += TAIL

audio = np.concatenate(chunks)
audio = audio / max(1e-6, np.abs(audio).max()) * 0.89
with wave.open(str(out / "voce.wav"), "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
    w.writeframes((audio * 32767).astype(np.int16).tobytes())
(out / "cues.json").write_text(json.dumps({"duration": round(t, 3), "cues": cues}, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"durata totale {t:.1f}s")
