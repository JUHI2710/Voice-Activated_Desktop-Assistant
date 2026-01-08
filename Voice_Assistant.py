import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser
import os
import time

recognizer = sr.Recognizer()
engine = pyttsx3.init()

# Set voice and rate
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)
engine.setProperty('rate', 150)

def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()

def listen_command(prompt=False):
    if prompt:
        speak(prompt)
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)
    try:
        command = recognizer.recognize_google(audio)
        print("You said:", command)
        return command.lower()
    except sr.UnknownValueError:
        return ""
    except sr.RequestError:
        speak("Network error.")
        return ""

def greet_user():
    hour = datetime.datetime.now().hour
    if 0 <= hour < 12:
        speak("Good morning!")
    elif 12 <= hour < 18:
        speak("Good afternoon!")
    else:
        speak("Good evening!")
    speak("How can I assist you today?")

def process_command(command):
    if not command:
        speak("Sorry, I did not understand that.")
        return True

    if "open youtube" in command:
        webbrowser.open("https://www.youtube.com")
        speak("Opening YouTube")

    elif "open google" in command:
        webbrowser.open("https://www.google.com")
        speak("Opening Google")

    elif "time" in command:
        now = datetime.datetime.now().strftime("%I:%M %p")
        speak(f"The time is {now}")

    elif "open notepad" in command:
        os.system("notepad.exe")
        speak("Opening Notepad")

    elif "play music" in command:
        music_dir = "C:\\Users\\Juhi Singh\\Music"
        try:
            songs = os.listdir(music_dir)
            if songs:
                os.startfile(os.path.join(music_dir, songs[0]))
                speak("Playing music")
            else:
                speak("No music files found.")
        except Exception as e:
            speak(f"Unable to play music. {str(e)}")

    elif "open folder" in command:
        folder_path = "C:\\Users\\Juhi Singh\\Documents"
        os.startfile(folder_path)
        speak("Opening your folder")

    elif "search for" in command:
        query = command.replace("search for", "").strip()
        if query:
            webbrowser.open(f"https://www.google.com/search?q={query}")
            speak(f"Searching for {query}")
        else:
            speak("What would you like me to search for?")

    elif "what is your name" in command or "who are you" in command:
        speak("I am your Python voice assistant, here to help you.")

    elif "stop listening for" in command:
        words = command.split()
        try:
            index = words.index("for")
            seconds = int(words[index + 1])
            speak(f"Okay, stopping for {seconds} seconds.")
            time.sleep(seconds)
        except:
            speak("Please specify a number of seconds.")

    elif "exit" in command or "quit" in command:
        speak("Goodbye!")
        return False

    else:
        speak("Sorry, I didn't get that.")
        return True

    # Ask follow-up after successful command
    follow_up = listen_command("Is there anything else you need?")
    if "no" in follow_up or "nothing" in follow_up:
        speak("Thank you! Have a nice day!")
        return False
    return True

def main():
    greet_user()
    while True:
        command = listen_command()
        if not process_command(command):
            break

if __name__ == "__main__":
    main()
