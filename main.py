import threading
import sys

try:
    import pyaudio
    import numpy as np
    import matplotlib.pyplot as plt
    import speech_recognition as sr
    from speech_recognition import AudioData
except ImportError as e:
    print(f"Missing Library: {e}")
    sys.exit(1)

stop_event = threading.Event()

def wait_for_enter():
    input()
    stop_event.set()

def record_audio(label):
    stop_event.clear()
    p = pyaudio.Pyaudio()
    stream = p.open(format=pyaudio.paInt16, channels=1, rate=16000, input=True, frames_per_buffer=1024)
    frames = []

    print(f"Recording {label}... Press Enter to stop.")
    threading.Thread(target=wait_for_enter, daemon=True).start()
    print("Recording started.", flush=True, end="")

    while not stop_event.is_set():
        frames.append(stream.read(1024, exception_on_overflow=False))
        print(".", flush=True, end="")
    print("✅ Recording stopped.")
    stream.stop_stream()

