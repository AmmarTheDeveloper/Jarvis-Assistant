import speech_recognition as sr

r = sr.Recognizer()

with sr.Microphone(device_index=2) as source:
    print("Speak now")
    audio = r.listen(source)

print(r.recognize_google(audio))