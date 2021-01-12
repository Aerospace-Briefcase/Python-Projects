import pywhatkit
import pyttsx3
import wikipedia
import speech_recognition as sr



listener = sr.Recognizer()
speaker = pyttsx3.init()

try:
    with sr.Microphone() as source:
        print("Listening......")
        voice = listener.listen(source)
        command = listener.recognize_google(voice)
        
        if "play" in command.lower():
            command = command.replace("play", "")
            speaker.say(f"Playing {command}")
            speaker.runAndWait()
            pywhatkit.playonyt(command)
        if "search" in command.lower():
            command = command.replace("search", "")
            speaker.say(f"Searching. Hang on")
            speaker.runAndWait()
            print(wikipedia.summary(command))
            speaker.say(wikipedia.summary(command))
            speaker.runAndWait()
       

except:
    pass
      