import speech_recognition as sr
import pyttsx3
import os
import webbrowser
import shutil

engine = pyttsx3.init()
recognizer = sr.Recognizer()

def speak(text):
    engine.say(text)
    engine.runAndWait()

def listen():
    with sr.Microphone() as source:
        print("🎙️ Listening...")
        audio = recognizer.listen(source)

        try:
            command = recognizer.recognize_google(audio)
            print("You said:", command)
            return command.lower()
        except:
            speak("sorry i didnt cath that")
            return ""

def perform_task(command):
    if "open recycle bin" in command:
        os.system("explorer.exe shell:RecycleBinFolder")
        speak("Recycle Bin opened.")

    elif "empty recycle bin" in command:
        os.system('PowerShell.exe -Command "Clear-RecycleBin -Force"')
        speak("Recycle Bin emptied.")

    elif "open youtube" in command:
        webbrowser.open("https://www.youtube.com")
        speak("Opening YouTube.")

    elif "open vs code" in command:
        os.startfile(r"C:\Users\jpart\OneDrive\Desktop\Visual Studio Code.lnk")
        speak("Opening visual studio code")

    elif "delete downloads" in command:
        downloads = os.path.expanduser("~/Downloads")
        for file in os.listdir(downloads):
            file_path = os.path.join(downloads, file)
            try:
                if os.path.isfile(file_path) or os.path.islink(file_path):
                    os.unlink(file_path)
                elif os.path.isdir(file_path):
                    shutil.rmtree(file_path)
            except Exception as e:
                print(f"Error: {e}")
        speak("Downloads folder cleared.")

    elif "shutdown" in command:
        speak("Shutting down in 10 seconds. Say cancel to abort.")
        import time
        time.sleep(10)
        os.system("shutdown /s /t 1")

    elif "open my github" in command:
        webbrowser.open("https://www.github.com/parthjoshii-sudo")
        speak ("Opening your github account")    

    elif "cancel" in command:
        speak("Shutdown canceled.")
    
    else:
        speak("sorry i cant do it yet")

while True:
    command = listen()
    if "exit" in command or "stop" in command:
        speak("Goodbye!")
        break
    perform_task(command)
