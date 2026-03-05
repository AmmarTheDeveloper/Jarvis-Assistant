import pyttsx3

engine = pyttsx3.init("sapi5")
voices = engine.getProperty("voices")

engine.setProperty("voice", voices[0].id)

for i, voice in enumerate(voices):
    print(i, voice.name)

engine.say("Hello Ammar, I am working")
engine.runAndWait()