"""Transcribe un vídeo/audio con marcas de tiempo por palabra.
Uso: python3 transcribir.py <archivo> [salida.json] [modelo]
Decodifica con ffmpeg (evita incompatibilidades de PyAV) y usa faster-whisper.
"""
import json, subprocess, sys
import numpy as np
from faster_whisper import WhisperModel

src = sys.argv[1]
out = sys.argv[2] if len(sys.argv) > 2 else src.rsplit(".", 1)[0] + ".transcripcion.json"
modelo = sys.argv[3] if len(sys.argv) > 3 else "small"

pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-f", "s16le", "-ac", "1", "-ar", "16000", "-"],
                     capture_output=True, check=True).stdout
audio = np.frombuffer(pcm, np.int16).astype(np.float32) / 32768.0

m = WhisperModel(modelo, device="cpu", compute_type="int8")
segs, info = m.transcribe(audio, language="es", word_timestamps=True, vad_filter=True)
data = [{"start": s.start, "end": s.end, "text": s.text.strip(),
         "words": [{"start": w.start, "end": w.end, "word": w.word.strip()} for w in (s.words or [])]}
        for s in segs]
json.dump(data, open(out, "w"), ensure_ascii=False, indent=1)
print(f"OK: {len(data)} segmentos, {info.duration:.1f}s → {out}")
