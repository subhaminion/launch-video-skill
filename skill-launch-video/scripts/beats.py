"""Beat grid for timing scene cuts to music.
Usage: python3 beats.py music.m4a     (needs: pip install librosa)
"""
import sys, subprocess, tempfile, os
import numpy as np, librosa
src = sys.argv[1]
wav = os.path.join(tempfile.mkdtemp(), "mono.wav")  # librosa can't open m4a/aac directly
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-ac", "1", "-ar", "22050", wav], check=True)
y, sr = librosa.load(wav, sr=None)
tempo, beats = librosa.beat.beat_track(y=y, sr=sr)
print("duration", round(len(y) / sr, 2), "s   tempo", round(float(np.atleast_1d(tempo)[0]), 1), "bpm")
print("beats", [round(float(x), 2) for x in librosa.frames_to_time(beats, sr=sr)])
rms = librosa.feature.rms(y=y, frame_length=sr, hop_length=sr)[0]
print("energy per second (0-1)", [round(float(x), 2) for x in rms / rms.max()])
env = librosa.onset.onset_strength(y=y, sr=sr)
fr = librosa.onset.onset_detect(onset_envelope=env, sr=sr)
print("strongest hits", sorted(round(float(x), 2) for x in librosa.frames_to_time(fr[np.argsort(env[fr])[-30:]], sr=sr)))
