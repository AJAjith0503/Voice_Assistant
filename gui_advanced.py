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
        self.root.geometry("700x800")
        self.root.resizable(False, False)
        self.root.configure(bg='#0f0f1a')  # Sleek dark background

        self.listening = False
        self.setup_ui()
        self.auto_start_assistant()  # Automatically start on launch

    def setup_ui(self):
        # Header with Branding
        header_frame = tk.Frame(self.root, bg='#0f0f1a')
        header_frame.pack(pady=15)

        try:
            logo = tk.PhotoImage(file="assets/assistant_icon.png")
            tk.Label(header_frame, image=logo, bg='#0f0f1a').pack()
            self.logo = logo  # Prevent garbage collection
        except Exception:
            pass  # If logo missing, silently ignore

        title = tk.Label(header_frame, text="Voice Assistant Pro", font=("Segoe UI", 28, "bold"), bg='#0f0f1a', fg='#00ffe7')
        title.pack()

        self.status_label = tk.Label(self.root, text="Status: Idle", font=("Segoe UI", 12), bg='#0f0f1a', fg='#bbbbbb')
        self.status_label.pack(pady=8)

        # Command Output Box
        self.output_box = tk.Text(
            self.root, height=20, width=80,
            font=("Consolas", 11), bg="#1a1a2e", fg="#ffffff",
            wrap=tk.WORD, bd=1, relief=tk.FLAT
        )
        self.output_box.pack(padx=30, pady=15)
        self.output_box.insert(tk.END, "Initializing Voice Assistant Pro...\n")
        self.output_box.configure(state='disabled')

        # Control Buttons
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("TButton",
                        foreground="#0f0f1a",
                        background="#00ffe7",
                        font=("Segoe UI", 12, "bold"),
                        padding=10)

        self.listen_btn = ttk.Button(self.root, text="🛑 Stop Assistant", command=self.toggle_listening)
        self.listen_btn.pack(pady=25)

        # Footer
        footer = tk.Label(self.root, text="© 2025 - Developed by Ajith K V", font=("Segoe UI", 9), bg='#0f0f1a', fg='#555555')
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
            self.auto_start_assistant()

    def auto_start_assistant(self):
        self.listening = True
        self.status_label.config(text="Status: Listening...")
        self.listen_btn.config(text="🛑 Stop Assistant")
        self.update_output("Assistant started automatically. Listening for commands...\n")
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
