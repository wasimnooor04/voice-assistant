# VOICE ASSISTANT MINI PROJECT MADE BY MOHAMMAD WASIM RAJA

import speech_recognition as sr
import pyttsx3
import webbrowser
import datetime


# I Install text-to-speech engine from terminal  

engine = pyttsx3.init()
                                                                                            
def speak(text):
    """Convert text to speech"""
    engine.say(text)
    engine.runAndWait()

def listen():
    """Listen for voice command and convert to text"""
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        audio = r.listen(source)

    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language="en-in")
        print(f"User said: {query}\n")
        return query.lower()
    except Exception as e:
        print("Sorry, I didn't catch that. Please say again...")
        return ""
    
    
# Here is a command process(where i paste a social media website)

def run_command(command):
    """Execute commands based on voice input"""
    if "time " in command:
        time = datetime.datetime.now().strftime("%D:%M:%Y")
        speak(f"The time is{time}")
    elif "open google" in command:
        webbrowser.open("https://www.google.com")
        speak("Opening Google")
    elif "open linkedin" in command:
        webbrowser.open("https://www.linkedin.com/feed/")
        speak("Opening Linkdin")
    elif "open mx player" in command:
        webbrowser.open("https://www.mxplayer.in")
        speak("Opening MX Player")
    elif "open gpt" in command:
        webbrowser.open("https://chatgpt.com")
        speak("Opening GPT")
    elif "open code" in command:
        webbrowser.open("https://www.codechef.com")
        speak("Opening Code")
    elif "open telegram" in command:
        webbrowser.open("http://web.telegram.org")
        speak("Opening Telegram")
    elif "open jiocinema" in command:
        webbrowser.open("https://www.jiocinema.com")
        speak("Opening Jiocinema")
    elif "open school" in command:
        webbrowser.open("https://www.masaischool.com")
        speak("Opening School")
    elif "open github" in command:
        webbrowser.open("https://github.com")
        speak("Opening Github")
    elif "open youtube" in command:
        webbrowser.open("https://www.youtube.com")
        speak("Opening YouTube")
    elif "open instagram" in command:
        webbrowser.open("https://www.instagram.com")
        speak("Opening Instagram")
    elif "open tit" in command:
        webbrowser.open("https://onlinefeestechnocrats.in")
        speak("Opening TIT")
    elif "exit" in command or "quit" in command:
        speak("Goodbye! Have a nice day.")
        exit()
    else:
        speak("I don't know that command yet.")


# This is a Main program where the assistant tell you to say something 

def main():
    speak("I am a personal voice assistant created by Wasim. How may i assist you today")
    while True:
        command = listen()
        if command:
            run_command(command)

if _name_ == "_main_":
    main()

# END
