import speech_recognition as sr
import webbrowser
import pyttsx3
import gtts

r = sr.Recognizer()
engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

def searchYoutube(text):
    search = text.lower().split("youtube ")[1].replace(" ", "+")
    return f"https://www.youtube.com/results?search_query={search}"

def processCommand(cmd):
    print(cmd)
    if "open google" in cmd.lower():
        webbrowser.open("https://google.com")
    if "gpt" in cmd.lower():
        webbrowser.open("https://chatgpt.com")
    if "open github" in cmd.lower():
        webbrowser.open("https://github.com")
    if "open linkedin" in cmd.lower():
        webbrowser.open("https://linkedin.com")
    if "need job" in cmd.lower():
        webbrowser.open("https://linkedin.com/jobs")
    if "open youtube" in cmd.lower():
        webbrowser.open("https://www.youtube.com/")
    if "song" in cmd.lower():
        webbrowser.open("https://www.youtube.com/watch?v=PTZgxW_3LIQ&list=PL_5-CEC2jcIA6Jf98dZ-gNnSWo13aw23k")
    if "search youtube" in cmd.lower():
        webbrowser.open(searchYoutube(cmd))

if __name__ == "__main__":
    speak("Jarvis Initializing...")
    while(1):
        r = sr.Recognizer()
        
        try:
            with sr.Microphone() as source:
                print("Listening...")
                audio = r.listen(source, timeout=5, phrase_time_limit=None)
            text = r.recognize_google(audio)
            print(text)
            # Listen for wake word "Jarvis" from user
            if "jarvis" in text.lower():
                speak("How can i help you?")
                
                # Listen for actual command from user
                with sr.Microphone() as source:
                    print("Jarvis activated...")
                    audio = r.listen(source, timeout=5, phrase_time_limit=None)
                    command = r.recognize_google(audio)

                    processCommand(command)
                    
        except sr.WaitTimeoutError:
            print("Waited too long...")
        except sr.UnknownValueError:
            print("Could not understand audio.")
        except sr.RequestError:
            print("Speech Recognition service unavailable.")
        except Exception as e:
            print(f"Error: {e}")