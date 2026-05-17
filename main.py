import speech_recognition as sr
import pyttsx3
import webbrowser
import os
import time
import threading
import tkinter as tk
from datetime import datetime
import pyautogui

# =========================
# ENGINE
# =========================

engine = pyttsx3.init()
engine.setProperty('rate', 170)

wake_word = "hey unique ai"
last_command = ""
cooldown = 2
last_time = 0

# =========================
# SPEAK (SAFE)
# =========================

def speak(text):
    try:
        msg = "UNIQUE AI: " + text
        print(msg)

        engine.say(msg)
        engine.runAndWait()
    except Exception as e:
        print("Voice Error:", e)

# =========================
# LISTEN (FIXED SAFE VERSION)
# =========================

def listen():
    r = sr.Recognizer()

    try:
        with sr.Microphone() as source:
            print("🎤 Listening...")
            r.adjust_for_ambient_noise(source, duration=0.5)

            audio = r.listen(source, timeout=5, phrase_time_limit=6)
            cmd = r.recognize_google(audio).lower().strip()

            print("YOU:", cmd)
            return cmd

    except sr.WaitTimeoutError:
        return ""
    except sr.UnknownValueError:
        return ""
    except Exception as e:
        print("Mic Error:", e)
        return ""

# =========================
# WAKE WORD
# =========================

def wait_for_wake_word():
    while True:
        cmd = listen()
        if wake_word in cmd:
            speak("Yes, I am listening")
            return

# =========================
# WHATSAPP (OPTIONAL)
# =========================

def send_whatsapp(number, message):
    speak("Opening WhatsApp Web")
    url = f"https://web.whatsapp.com/send?phone={number}&text={message}"
    webbrowser.open(url)
    time.sleep(8)
    pyautogui.press("enter")
    speak("Message sent")

# =========================
# UI (RUNS SAFE)
# =========================

def ui():
    root = tk.Tk()
    root.title("UNIQUE AI")
    root.geometry("400x250")
    root.configure(bg="black")

    tk.Label(root, text="UNIQUE AI", fg="cyan", bg="black",
             font=("Arial", 20, "bold")).pack(pady=20)

    tk.Label(root, text="SYSTEM ACTIVE", fg="lime", bg="black").pack()

    tk.Label(root, text="Listening...", fg="white", bg="black").pack(pady=10)

    root.mainloop()

# =========================
# AI BRAIN
# =========================

def ai_brain(cmd):
    if "who are you" in cmd:
        speak("I am UNIQUE AI")

    elif "time" in cmd:
        speak(datetime.now().strftime("%I:%M %p"))

    elif "date" in cmd:
        speak(datetime.now().strftime("%d %B %Y"))

    else:
        speak("Command not recognized")

# =========================
# MAIN RUNNER (FIXED)
# =========================

def run(cmd):
    global last_command, last_time

    now = time.time()

    if cmd == last_command and (now - last_time) < cooldown:
        print("⛔ Duplicate blocked")
        return

    last_command = cmd
    last_time = now

    # WEB
    if cmd == "open google":
        webbrowser.open("https://google.com")

    elif cmd == "open youtube":
        webbrowser.open("https://youtube.com")

    elif "search youtube for" in cmd:
        q = cmd.replace("search youtube for", "")
        webbrowser.open("https://youtube.com/results?search_query=" + q.replace(" ", "+"))

    elif "search google for" in cmd:
        q = cmd.replace("search google for", "")
        webbrowser.open("https://google.com/search?q=" + q.replace(" ", "+"))

    # APPS
    elif cmd == "open notepad":
        os.system("notepad")

    elif cmd == "open calculator":
        os.system("calc")

    # SCREENSHOT FIXED
    elif cmd == "take screenshot":
        try:
            img = pyautogui.screenshot()
            name = f"shot_{int(time.time())}.png"
            img.save(name)
            speak("Screenshot saved")
        except:
            speak("Screenshot failed")

    elif cmd == "exit":
        speak("Shutting down UNIQUE AI")
        exit()

    else:
        ai_brain(cmd)

# =========================
# START
# =========================

threading.Thread(target=ui, daemon=True).start()

speak("UNIQUE AI is starting")

# =========================
# MAIN LOOP (FIXED FLOW)
# =========================

while True:
    try:
        print("\nSay: hey unique ai")

        wait_for_wake_word()

        command = listen()

        if command:
            run(command)

        time.sleep(0.5)

    except Exception as e:
        print("Loop Error:", e)
        speak("System error but still running")
