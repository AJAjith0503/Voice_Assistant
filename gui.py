# voice_assistant_pro/gui.py

import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk
from datetime import datetime
import threading
from main import take_command, execute_command, speak

class VoiceAssistantGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Voice Assistant Pro")
        self.root.geometry("600x700")
        self.root.resizable(False, False)
        self.root.configure(bg='#1e1e2f')  # Dark professional background

        self.listening = False
        self.setup_ui()

    def setup_ui(self):
        # Header Section
        header_frame = tk.Frame(self.root, bg='#1e1e2f')
        header_frame.pack(pady=20)

        title = tk.Label(header_frame, text="Voice Assistant Pro", font=("Segoe UI", 26, "bold"), bg='#1e1e2f', fg='#00ffd5')
        title.pack()

        self.status_label = tk.Label(self.root, text="Status: Idle", font=("Segoe UI", 12), bg='#1e1e2f', fg='#cccccc')
        self.status_label.pack(pady=5)

        # Output Box
        self.output_box = tk.Text(self.root, height=18, width=70, font=("Segoe UI", 11), bg="#2d2d3a", fg="#ffffff", wrap=tk.WORD, bd=0, relief=tk.FLAT)
        self.output_box.pack(padx=20, pady=10)
        self.output_box.insert(tk.END, "Welcome to Voice Assistant Pro. Click 'Start Assistant' to begin.\n")
        self.output_box.configure(state='disabled')

        # Button Section
        button_style = ttk.Style()
        button_style.theme_use("clam")
        button_style.configure("TButton", foreground="#1e1e2f", background="#00ffd5", font=("Segoe UI", 12, "bold"), padding=10)
        self.listen_btn = ttk.Button(self.root, text="🎙️ Start Assistant", command=self.toggle_listening)
        self.listen_btn.pack(pady=30)

        # Footer Note
        footer = tk.Label(self.root, text="Assistant by Ajith K V", font=("Segoe UI", 10), bg='#1e1e2f', fg='#888888')
        footer.pack(side=tk.BOTTOM, pady=10)

        self.greet_user()

    def greet_user(self):
        now = datetime.now()
        hour = now.hour
        greeting = "Good morning"
        if 12 <= hour < 18:
            greeting = "Good afternoon"
        elif hour >= 18:
            greeting = "Good evening"

        speak("Hi Aj")
        speak(f"{greeting}, Aj")
        speak("What can I help you with, Aj?")
        self.update_output(f"Assistant: Hi Aj\n{greeting}, Aj\nWhat can I help you with, Aj?\n")

    def toggle_listening(self):
        if self.listening:
            self.listening = False
            self.status_label.config(text="Status: Idle")
            self.listen_btn.config(text="🎙️ Start Assistant")
            self.update_output("Assistant stopped.\n")
        else:
            self.listening = True
            self.status_label.config(text="Status: Listening...")
            self.listen_btn.config(text="🛑 Stop Assistant")
            self.update_output("Assistant started. Listening for commands...\n")
            threading.Thread(target=self.listen_command).start()

    def listen_command(self):
        while self.listening:
            query = take_command()
            if not self.listening:
                break
            if query:
                if "stop" in query:
                    self.toggle_listening()
                    speak("Stopping assistant.")
                    break
                self.update_output(f"You said: {query}\n")
                self.status_label.config(text="Status: Executing Command...")
                execute_command(query)
                self.status_label.config(text="Status: Listening...")
            else:
                self.update_output("No command recognized.\n")

    def update_output(self, message):
        self.output_box.configure(state='normal')
        self.output_box.insert(tk.END, message)
        self.output_box.configure(state='disabled')
        self.output_box.see(tk.END)

if __name__ == "__main__":
    root = tk.Tk()
    app = VoiceAssistantGUI(root)
    root.mainloop()