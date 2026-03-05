import speech_recognition as sr
from gtts import gTTS
import os
import datetime

recognizer = sr.Recognizer()

def speak(text):

    tts = gTTS(text)
    tts.save("response.mp3")
    os.system("start response.mp3")

def listen():

    with sr.Microphone() as source:
        print("Listening...")
        audio = recognizer.listen(source)

    try:
        command = recognizer.recognize_google(audio)
        print("You said:", command)
        return command.lower()

    except:
        return ""

while True:

    command = listen()

    if "hello" in command:
        speak("Hello, how can I help you")

    elif "time" in command:
        now = datetime.datetime.now().strftime("%H:%M")
        speak("The time is " + now)

    elif "exit" in command:
        speak("Goodbye")
        break