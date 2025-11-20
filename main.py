# voice_assistant_pro/main.py

import speech_recognition as sr
import pyttsx3
import webbrowser
import datetime
import wikipedia
import os

engine = pyttsx3.init()
engine.setProperty('rate', 160)

def speak(text):
    engine.say(text)
    engine.runAndWait()

def take_command():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.adjust_for_ambient_noise(source)
        audio = r.listen(source)
    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language='en-in')
        print(f"User said: {query}")
        return query.lower()
    except:
        speak("Sorry, I didn't catch that.")
        return ""

def execute_command(query):
    query = query.lower()

    if "open youtube" in query:
        webbrowser.open("https://youtube.com")
        speak("Opening YouTube")

    elif "time" in query:
        speak(datetime.datetime.now().strftime("The time is %I:%M %p"))

    elif "search wikipedia" in query:
        speak("What should I search?")
        topic = take_command()
        result = wikipedia.summary(topic, sentences=2)
        speak(result)

    elif "tell me a joke" in query:
        import pyjokes
        joke = pyjokes.get_joke()
        speak(joke)
        
    elif "open spotify" in query:
        from tasks.music import play_spotify
        speak(play_spotify())

    elif "send email" in query:
        from tasks.email_sender import send_email
        result = send_email()
        speak(result)
        
    elif "chat with me" in query:
        speak("Entering ChatGPT mode. Say 'exit chat' to stop.")
        from tasks.chatgpt import ask_openai
        while True:
            user_input = take_command()
            if "exit chat" in user_input or "stop" in user_input:
                speak("Exiting ChatGPT mode.")
                break
            response = ask_openai(user_input)
            speak(response)


    elif "lock my pc" in query:
        os.system("rundll32.exe user32.dll,LockWorkStation")

    elif "shutdown" in query:
        speak("Shutting down the system.")
        os.system("shutdown /s /t 1")

    elif "restart" in query:
        speak("Restarting the system.")
        os.system("shutdown /r /t 1")

    elif "play music" in query:
        music_dir = "E:\\Music"  # Change this to your folder
        songs = os.listdir(music_dir)
        os.startfile(os.path.join(music_dir, songs[0]))

    elif "set alarm" in query:
        from tasks.alarm import set_alarm
        set_alarm()

    elif "take a note" in query:
        speak("What should I write?")
        note = take_command()
        with open("notes.txt", "a") as f:
            f.write(note + "\n")
        speak("Note saved.")

    elif "calculate" in query:
        speak("What do you want to calculate?")
        expr = take_command()
        try:
            result = eval(expr)
            speak(f"The result is {result}")
        except:
            speak("Sorry, I couldn't calculate that.")

    elif "chat with me" in query:
        from tasks.chatgpt import ask_openai
        while True:
            q = take_command()
            if "exit chat" in q or "stop" in q:
                speak("Exiting chat mode.")
                break
            response = ask_openai(q)
            speak(response)
            
    elif "weather in" in query:
        from tasks.weather import get_weather
        city = query.split("in")[-1].strip()
        speak(get_weather(city))
        
    elif "send whatsapp" in query:
        from tasks.whatsapp_assistant import send_whatsapp_message
        send_whatsapp_message()

        
    elif "open camera" in query or "take photo" in query or "ok" in query:
        from tasks.camera_capture import capture_photo
        capture_photo()
        
    # Amazon search
    elif "search for" in query and "on amazon" in query:
        try:
            item = query.split("search for")[-1].split("on amazon")[0].strip()
            speak(f"Searching for {item} on Amazon.")
            url = f"https://www.amazon.in/s?k={item.replace(' ', '+')}"
            webbrowser.open(url)
        except:
            speak("Sorry, I couldn't understand what to search on Amazon.")

    # Flipkart search
    elif "search for" in query and "on flipkart" in query:
        try:
            item = query.split("search for")[-1].split("on flipkart")[0].strip()
            speak(f"Searching for {item} on Flipkart.")
            url = f"https://www.flipkart.com/search?q={item.replace(' ', '+')}"
            webbrowser.open(url)
        except:
            speak("Sorry, I couldn't understand what to search on Flipkart.")

    # YouTube search
    elif "search for" in query and "on youtube" in query:
        try:
            item = query.split("search for")[-1].split("on youtube")[0].strip()
            speak(f"Searching for {item} on YouTube.")
            url = f"https://www.youtube.com/results?search_query={item.replace(' ', '+')}"
            webbrowser.open(url)
        except:
            speak("Sorry, I couldn't understand what to search on YouTube.")


        else:
            speak("Sorry, I don't understand this command yet.")

def main():
    speak("Hello, I am your personal assistant. How can I help you today?")
    while True:
        query = take_command()
        if query:
            if "exit" in query or "stop" in query:
                speak("Goodbye!")
                break
            execute_command(query)

if __name__ == "__main__":
    main()
