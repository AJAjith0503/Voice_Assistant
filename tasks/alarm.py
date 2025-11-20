import time
import datetime
import pyttsx3

def set_alarm():
    engine = pyttsx3.init()
    alarm_time = input("Enter time in HH:MM format: ")
    engine.say(f"Alarm set for {alarm_time}")
    engine.runAndWait()
    
    while True:
        now = datetime.datetime.now().strftime("%H:%M")
        if now == alarm_time:
            engine.say("Wake up! It's time.")
            engine.runAndWait()
            break
        time.sleep(30)
