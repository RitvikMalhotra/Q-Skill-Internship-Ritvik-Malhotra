import speech_recognition as sr
import pyttsx3
import datetime
import wikipedia
import requests

# ---------------- CONFIG ----------------
LISTEN_TIME = 5
recognizer = sr.Recognizer()
engine = pyttsx3.init()

# ---------------- VOICE SETUP ----------------
def set_voice(gender):
    voices = engine.getProperty("voices")

    for voice in voices:
        if gender == "male" and "male" in voice.name.lower():
            engine.setProperty("voice", voice.id)
            return
        if gender == "female" and "female" in voice.name.lower():
            engine.setProperty("voice", voice.id)
            return

    # fallback
    engine.setProperty("voice", voices[0].id)

# ---------------- SPEAK ----------------
def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()

# ---------------- LISTEN ----------------
def listen():
    with sr.Microphone() as source:
        recognizer.adjust_for_ambient_noise(source)
        print(f"Listening for {LISTEN_TIME} seconds...")
        try:
            audio = recognizer.listen(source, timeout=LISTEN_TIME)
            text = recognizer.recognize_google(audio)
            print("You said:", text)
            return text.lower()
        except:
            return None

# ---------------- VOICE CHOICE ----------------
def choose_voice():
    speak("Please choose a voice. Say male or female.")

    while True:
        choice = listen()
        if not choice:
            continue

        if "male" in choice:
            set_voice("male")
            speak("Male voice selected.")
            break

        if "female" in choice:
            set_voice("female")
            speak("Female voice selected.")
            break

# ---------------- INTENT ----------------
def detect_intent(text):
    if "time" in text:
        return "time"
    if "weather" in text:
        return "weather"
    if "news" in text:
        return "news"
    return "wiki"

# ---------------- FEATURES ----------------
def get_time():
    return datetime.datetime.now().strftime("The time is %H:%M")

def get_weather(city):
    try:
        response = requests.get(f"https://wttr.in/{city}?format=3", timeout=5)
        return response.text
    except:
        return "I am having trouble fetching the weather."

def get_news():
    return (
        "Here are today's headlines. "
        "Global markets are mixed, technology stocks are rising, "
        "and major global developments are ongoing."
    )

def get_wiki(query):
    try:
        return wikipedia.summary(query, sentences=2)
    except:
        return "I could not find information on that topic."

# ---------------- MAIN LOOP ----------------
def run_assistant():
    choose_voice()
    speak("Hello, I am your voice assistant. How can I help you?")

    while True:
        query = listen()
        if not query:
            continue

        if "stop" in query or "exit" in query:
            speak("Goodbye.")
            break

        intent = detect_intent(query)

        if intent == "time":
            speak(get_time())

        elif intent == "weather":
            speak("Which city?")
            city = listen()
            if city:
                speak(get_weather(city))

        elif intent == "news":
            speak(get_news())

        else:
            speak(get_wiki(query))

        speak("Do you want me to stop or continue?")

# ---------------- START ----------------
if __name__ == "__main__":
    run_assistant()
