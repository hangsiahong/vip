# VIP - Voice Improvise Program

Speak in Khmer, get English text for coding specs. Built for vibe coding.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install sounddevice scipy pyperclip
```

## Usage

```bash
python vip.py
```

1. Press **ENTER** to start recording
2. Speak in Khmer about your coding specs
3. Press **ENTER** to stop
4. English translation is copied to clipboard

## Requirements

- Python 3.12+
- [Gemini CLI](https://github.com/google-gemini/gemini-cli) installed and authenticated
- Microphone access

## Roadmap

### Improvements
- [ ] **Streaming output** - Show translation as it's generated instead of waiting
- [ ] **Voice activity detection** - Auto-stop when silence detected
- [ ] **Hotkey mode** - Global hotkey to record from anywhere (not just terminal)
- [ ] **Multiple languages** - Support other source languages besides Khmer
- [ ] **Custom prompts** - Allow user to customize translation style
- [ ] **History** - Save previous translations for reference
- [ ] **Audio feedback** - Beep when recording starts/stops
- [ ] **GUI version** - Simple menu bar app for macOS
- [ ] **Faster model switching** - Auto-select fastest available model
- [ ] **Offline mode** - Use local Whisper for transcription when offline

### Maybe Later
- [ ] VS Code extension integration
- [ ] Direct output to active application (no clipboard needed)
- [ ] Support for image inputs (screenshots of code)
