import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser
engine = pyttsx3.init()

engine.setProperty(
    "rate",
    150
)


def speak(text):
    engine.say(text)
    engine.runAndWait()


def listen():
    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        print("Listening...")

        recognizer.adjust_for_ambient_noise(source)

        audio = recognizer.listen(source)

    try:
        command = recognizer.recognize_google(audio)

        command = command.lower()

        print("You said:", command)

        return command

    except sr.UnknownValueError:
        speak("Sorry, I did not understand. Please repeat.")
        return ""

    except sr.RequestError:
        speak("Speech service is unavailable.")
        return ""


def tell_time():
    current_time = datetime.datetime.now().strftime("%I:%M %p")

    speak(
        f"The current time is {current_time}"
    )


def tell_date():
    current_date = datetime.datetime.now().strftime("%d %B %Y")

    speak(
        f"Today's date is {current_date}"
    )


def search_web(query):
    url = (
        + query
    )

    webbrowser.open(url)

    speak(
        f"Searching for {query}"
    )


def assistant():
    speak(
        "Hello, I am your voice assistant. How can I help you?"
    )

    while True:

        command = listen()

        if command == "":
            continue

        if "hello" in command or "hi" in command:
            speak(
                "Hello, nice to meet you."
            )

        elif "time" in command:
            tell_time()

        elif "date" in command:
            tell_date()

        elif "search" in command:
            speak(
                "What should I search for?"
            )

            query = listen()

            if query:
                search_web(query)

        elif "exit" in command or "stop" in command or "quit" in command:
            speak(
                "Goodbye. Have a nice day."
            )

            break

        else:
            speak(
                "I do not know that command yet."
            )


assistant()