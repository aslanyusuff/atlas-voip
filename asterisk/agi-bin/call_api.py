#!/usr/bin/env python3

import sys
import requests
import os
from gtts import gTTS
import subprocess

# AGI flush
while True:
    line = sys.stdin.readline().strip()
    if line == "":
        break

# API
try:
    res = requests.post(
        "http://host.docker.internal:5092/api/chat",
        json={"message": "Merhaba"},
        timeout=5
    )
    text = res.json().get("response", "boş cevap")

except Exception as e:
    text = str(e)

# path
sound_dir = "/var/lib/asterisk/sounds/custom"
os.makedirs(sound_dir, exist_ok=True)

mp3_path = f"{sound_dir}/response.mp3"
wav_path = f"{sound_dir}/response.wav"

# TTS -> MP3
tts = gTTS(text=text, lang="tr")
tts.save(mp3_path)

# 🔥 MP3 -> WAV (ASTERISK FIX)
subprocess.run([
    "ffmpeg", "-y",
    "-i", mp3_path,
    "-ar", "8000",
    "-ac", "1",
    "-acodec", "pcm_s16le",
    "-f", "wav",
    wav_path
])

print("VERBOSE \"TTS done\" 1")