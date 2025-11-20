import pywhatkit
import datetime
import pyttsx3
import speech_recognition as sr

engine = pyttsx3.init()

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
        print(f"You said: {query}")
        return query.lower()
    except:
        speak("Sorry, I didn't catch that.")
        return ""

def send_whatsapp_message():
    try:
        speak("Please say the 10-digit phone number with country code. For example, plus nine one nine876543210.")
        number = take_command().replace(" ", "").replace("plus", "+").replace("nine", "9").replace("eight", "8").replace("seven", "7").replace("six", "6").replace("five", "5").replace("four", "4").replace("three", "3").replace("two", "2").replace("one", "1").replace("zero", "0")

        speak("What message should I send?")
        message = take_command()

        now = datetime.datetime.now()
        send_minute = (now.minute + 2) % 60
        send_hour = now.hour if (now.minute + 2) < 60 else now.hour + 1

        speak(f"Sending your message to {number}")
        pywhatkit.sendwhatmsg(number, message, send_hour, send_minute, wait_time=10, tab_close=True)
        speak("Message has been scheduled successfully.")
    except Exception as e:
        print(e)
        speak("Something went wrong while trying to send the WhatsApp message.")
