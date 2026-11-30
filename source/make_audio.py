"""Generate narration MP3s for each stop with Kokoro TTS.
Usage: python3 make_audio.py [stop numbers...]   (no args = all)"""
import re, sys, subprocess, numpy as np, soundfile as sf
from num2words import num2words
from kokoro_onnx import Kokoro
from tour import ALL, EXTRA, SAY
ALL = ALL + EXTRA

import os
TTS = os.environ.get("TTS_DIR", "/home/claude/tts")
MODEL = os.path.join(TTS, "kokoro-v1.0.onnx")
VOICES = os.path.join(TTS, "voices-v1.0.bin")
VOICE, SPEED = "af_heart", 0.95
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "audio")

def year(y):
    y = int(y); hi, lo = divmod(y, 100)
    if lo == 0: return f"{num2words(hi)} hundred"
    if lo < 10: return f"{num2words(hi)} oh {num2words(lo)}"
    return f"{num2words(hi)} {num2words(lo)}"

def addr(n):
    n = int(n); hi, lo = divmod(n, 100)
    if lo == 0: return f"{num2words(hi)} hundred"
    if lo < 10: return f"{num2words(hi)} oh {num2words(lo)}"
    return f"{num2words(hi)} {num2words(lo)}"

def decade(m):
    w = year(m.group(1)).split(" ")
    w[-1] = w[-1][:-1] + "ies" if w[-1].endswith("y") else w[-1] + "s"
    return " ".join(w)

# Minnesota place names, as locals say them, given to the narrator as exact sounds (IPA).
PHON = {"Le Sueur": "lˈi sˈuːɚ", "Mankato": "mæŋkˈeɪɾoʊ", "Shakopee": "ʃˈɑːkəpi",
        "Kasota": "kəsˈoʊɾə", "Pembina": "pˈɛmbɪnə"}

def speakable(t):
    for k, v in SAY.items(): t = t.replace(k, v)
    t = t.replace("about 1,658 people", "about sixteen hundred and fifty-eight people")
    t = re.sub(r"\b(20[0-2]\d)\b", lambda m: num2words(int(m.group(1)), to="year"), t)
    t = re.sub(r"\b(\d{3})-(\d{3})-(\d{4})\b",
               lambda m: ", ".join(" ".join(num2words(int(c)) for c in g) for g in m.groups()), t)
    t = re.sub(r"\b(1[89]\d0)s\b", decade, t)
    t = re.sub(r"\b(1[89]\d\d)\b", lambda m: year(m.group(1)), t)
    t = re.sub(r"\b([1-7]\d\d)\b", lambda m: addr(m.group(1)), t)
    t = t.replace("Co.", "Company").replace("J. Gerkan", "J Gerkan").replace("F. Poehler", "F Poehler")
    t = t.replace("&", "and")
    # Abbreviations: spell out titles and drop periods so the narrator doesn't stop mid-name.
    t = re.sub(r"M\.D\.(\s+[A-Z])", r"M D§\1", t)
    for a, b in [("Mrs. ", "Missus "), ("Mr. ", "Mister "), ("Dr. ", "Doctor "), ("St. ", "Saint "),
                 ("U.S.", "U S"), ("A.D.", "A D"), ("M.D.", "M D"), ("V-J", "V J")]:
        t = t.replace(a, b)
    t = re.sub(r"\b([A-Z])\. (?=[A-Z])", r"\1 ", t)   # initials: "Joseph R. Brown" -> "Joseph R Brown"
    t = t.replace("M D§", "M D.")
    return t

_TOK = None
def synth(k, para):
    """Speak a paragraph, with PHON names spliced in as exact phonemes."""
    global _TOK
    from kokoro_onnx.tokenizer import Tokenizer
    _TOK = _TOK or Tokenizer()
    t = speakable(para)
    pat = re.compile(r"\b(" + "|".join(map(re.escape, PHON)) + r")\b")
    if not pat.search(t):
        return k.create(t, voice=VOICE, speed=SPEED, lang="en-us")
    ph = []
    for i, piece in enumerate(pat.split(t)):
        if i % 2: ph.append(PHON[piece])
        elif piece.strip(): ph.append(_TOK.phonemize(piece, "en-us"))
    return k.create(" ".join(ph), voice=VOICE, speed=SPEED, lang="en-us", is_phonemes=True)

def main(which):
    k = Kokoro(MODEL, VOICES)
    for st in ALL:
        if which and st["slug"] not in which: continue
        parts = []
        for para in st["script"]:
            samples, sr = synth(k, para)
            parts += [samples, np.zeros(int(sr * 0.55), dtype=samples.dtype)]
        audio = np.concatenate([np.zeros(int(sr*0.3), dtype=parts[0].dtype)] + parts)
        wav = f"/tmp/{st['slug']}.wav"; sf.write(wav, audio, sr)
        mp3 = f"{OUT}/{st['slug']}.mp3"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", wav, "-af", "loudnorm=I=-16:TP=-1.5",
                        "-ac", "1", "-b:a", "64k", mp3], check=True)
        print(st["slug"], f"{len(audio)/sr:.0f}s", mp3)

if __name__ == "__main__":
    import os; os.makedirs(OUT, exist_ok=True)
    main(sys.argv[1:])
