# tasks/camera_capture.py

import cv2
import pyttsx3
import datetime
import os
import time
import speech_recognition as sr

engine = pyttsx3.init()
engine.setProperty('rate', 160)

def speak(text):
    engine.say(text)
    engine.runAndWait()

def take_voice_command():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening for capture command...")
        r.adjust_for_ambient_noise(source)
        audio = r.listen(source)
    try:
        command = r.recognize_google(audio, language='en-in')
        print("Command received:", command)
        return command.lower()
    except:
        speak("Sorry, I didn't catch that.")
        return ""

def capture_photo():
    speak("Opening camera. Say 'capture' to take the photo.")
    cam = cv2.VideoCapture(0)

    if not cam.isOpened():
        speak("Sorry, I cannot access the camera.")
        return

    cv2.namedWindow("Camera - Say 'Capture' to Take Photo")

    while True:
        ret, frame = cam.read()
        if not ret:
            speak("Failed to read from camera.")
            break

        cv2.imshow("Camera - Say 'Capture' to Take Photo", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

        command = take_voice_command()
        if "capture" in command:
            folder = "captured_photos"
            os.makedirs(folder, exist_ok=True)
            filename = os.path.join(folder, f"photo_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.png")
            cv2.imwrite(filename, frame)
            speak("Photo captured successfully.")
            break

    cam.release()
    cv2.destroyAllWindows()
