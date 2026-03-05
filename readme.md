# Jarvis Virtual Assistant

This repository contains a simple voice-controlled virtual assistant built with PyQt5, `pyttsx3` for text-to-speech and `speech_recognition` for speech-to-text. Run the application with:

```bash
python main.py
```

## Getting Started
1. Activate the virtual environment (`Scripts\\Activate.ps1` on Windows).
2. Install dependencies from `requirements.txt`.
3. Run `main.py` and click the **Start** button to enable voice interaction.

> **Note:** Make sure your microphone and speakers are connected and allowed in Windows settings.

## Available Voice Commands
When listening, Jarvis responds to a variety of keywords and phrases. Speak clearly after the `listening...` prompt.

- **Basic interaction**
  - "Jarvis" – Jarvis will reply with a greeting: *"Hukoom, Merey aaqa"*.
  - "Hello" – Jarvis says hello back.
  - "How are you" – Jarvis responds with *"Perfect, sir"*.
  - "I am fine" – Jarvis replies *"That's great, sir"*.
  - "Thank you" – Jarvis says *"You are welcome, sir"*.

- **System control**
  - "Open notepad" – Opens Notepad and writes whatever you dictate next.
  - "Click my photo" – Searches for the Camera app, opens it and attempts to take a picture.
  - "Shutdown" / "Yes" – Powers off the computer (prompting for confirmation).

- **Media playback & control**
  - "Play <song/video>" – Plays the specified query on YouTube.
  - "Pause" / "Play" / "Mute" – Sends media key presses to control video/audio playback.
  - "Volume up" / "Volume down" – Adjusts system volume using the keyboard controller.

- **Web & searching**
  - "Open YouTube" – Prompts for a search term, then opens YouTube with that query.
  - "Search <term>" – Opens the Windows search (starts typing after pressing the Super key).
  - Any phrase containing ".com", ".co.in" or ".org" – Opens the corresponding website in a browser.
  - "Chrome" – Opens Google Chrome and enters a mini voice-controlled search/close loop.
  - "Send message" – Asks for a message then opens WhatsApp Web with the text.

- **Information**
  - "Time" – Jarvis speaks the current system time.
  - "Temperature" – Says the current temperature in Mumbai (hardcoded).
  - "location" – Uses IP-based geolocation to announce your current city/address.
  - "IPL score" – Fetches the current IPL cricket score and shows a desktop notification.
  - "Internet speed" – Measures download/upload speed using `speedtest` and speaks the results.
  - "Calculate <expression>" – Evaluates a mathematical expression spoken after "calculate".
  - "Joke" – Tells a joke using the `pyjokes` library.

- **Utilities**
  - "Screenshot" – Takes a screenshot and saves it as `ss.jpg`.
  - "Exit" / "Quit" / "Chup" – Stops Jarvis and exits the listening loop.

## Extending Jarvis
Add new command blocks inside the `mainT.start_conversation()` method in `main.py`. Use `speak()` to make Jarvis talk and `takeCommand()` to capture more speech.

## Troubleshooting
- No sound: check Windows volume mixer, ensure `pyttsx3` speaks outside the app.
- Microphone not recognized: run `check_audio_device.py` to list microphone indices and adjust `sr.Microphone(device_index=…)` accordingly.

---

This README outlines the capabilities of the Jarvis assistant and serves as a quick reference for users and developers.