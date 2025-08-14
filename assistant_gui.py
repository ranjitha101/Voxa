import customtkinter as ctk
import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser
import pyjokes
import threading

# Initialize voice engine
engine = pyttsx3.init()
r = sr.Recognizer()

# Function to speak
def speak(text):
    engine.say(text)
    engine.runAndWait()

# Function to listen to voice
def listen():
    with sr.Microphone() as source:
        status_label.configure(text="🎤 Listening...")
        audio = r.listen(source)
    try:
        command = r.recognize_google(audio)
        return command.lower()
    except:
        return ""

# Command handling
def process_command():
    command = listen()
    command_label.configure(text=f"You said: {command}")

    if "time" in command:
        time_now = datetime.datetime.now().strftime("%I:%M %p")
        speak(f"The time is {time_now}")

    elif "youtube" in command:
        speak("Opening YouTube")
        webbrowser.open("https://youtube.com")

    elif "google" in command:
        speak("What should I search for?")
        query = listen()
        command_label.configure(text=f"Searching Google for: {query}")
        webbrowser.open(f"https://google.com/search?q={query}")

    elif "joke" in command:
        joke = pyjokes.get_joke()
        speak(joke)
        command_label.configure(text=f"Joke: {joke}")

    elif "exit" in command or "quit" in command:
        speak("Goodbye!")
        app.destroy()

    else:
        speak("Sorry, I did not understand.")

    status_label.configure(text="✅ Ready")

# Thread for listening so GUI doesn't freeze
def start_listening():
    threading.Thread(target=process_command).start()

# GUI setup
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("🎤 Voice-Controlled Assistant")
app.geometry("500x400")

title_label = ctk.CTkLabel(app, text="🎤 Voice Assistant", font=("Arial", 24, "bold"))
title_label.pack(pady=10)

status_label = ctk.CTkLabel(app, text="✅ Ready", font=("Arial", 14))
status_label.pack(pady=5)

command_label = ctk.CTkLabel(app, text="", font=("Arial", 14))
command_label.pack(pady=10)

start_btn = ctk.CTkButton(app, text="🎙 Start Listening", command=start_listening, width=200, height=40)
start_btn.pack(pady=15)

exit_btn = ctk.CTkButton(app, text="❌ Exit", command=app.destroy, fg_color="red", hover_color="darkred", width=200, height=40)
exit_btn.pack(pady=10)

app.mainloop()
