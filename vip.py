import sounddevice as sd
from scipy.io.wavfile import write
import subprocess
import os
import pyperclip

fs = 16000
gemini_tmp = os.path.expanduser("~/.gemini/tmp/vip")
os.makedirs(gemini_tmp, exist_ok=True)
filename = os.path.join(gemini_tmp, "voice_input.wav")

print("=== Khmer Voice → English Text for Coding ===")
print("Press ENTER to start recording, ENTER again to stop")
print("Press Ctrl+C to quit\n")


def process_audio(recording, frames_recorded):
    print("Processing...")
    write(filename, fs, recording[:frames_recorded])

    prompt = """You are a Khmer-to-English translator for software development.

Listen to this audio (it's in Khmer) and:
1. Transcribe what was said
2. Translate/improvise it into clear, natural English
3. The context is for coding specifications and technical descriptions

Output ONLY the English translation, nothing else. Be concise but capture all technical details accurately."""

    try:
        full_prompt = f"{prompt}\n\n@{os.path.abspath(filename)}"
        cmd = ["gemini", "-p", full_prompt, "-m", "gemini-2.5-flash", "--yolo"]
        result = subprocess.run(cmd, capture_output=True, text=True)

        if result.returncode == 0:
            output = result.stdout.strip()
            print(f"\n--- English ---")
            print(output)
            try:
                pyperclip.copy(output)
                print("\n✓ Copied to clipboard")
            except:
                pass
            print("ENTER to record again.\n")
        else:
            print(f"Error: {result.stderr}")
    except Exception as e:
        print(f"Error: {e}")
    finally:
        if os.path.exists(filename):
            os.remove(filename)


while True:
    try:
        input("Press ENTER to start recording...")
        print("Recording... Press ENTER to stop.")

        recording = sd.rec(int(60 * fs), samplerate=fs, channels=1)
        start_time = __import__("time").time()

        input()
        elapsed = __import__("time").time() - start_time
        frames_recorded = int(elapsed * fs)
        sd.stop()
        process_audio(recording, frames_recorded)

    except KeyboardInterrupt:
        print("\nGoodbye!")
        break
