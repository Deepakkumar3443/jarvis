import speech_recognition as sr
import webbrowser
import pyttsx3
import traceback
import musiclibrary
import requests
import asyncio
from google import genai
import os


recognizer = sr.Recognizer()
engine = pyttsx3.init()

 
recognizer.energy_threshold = 300
recognizer.pause_threshold = 1
recognizer.dynamic_energy_threshold = True


def speak(text):
    print("Alexa:", text)
    engine.say(text)
    engine.runAndWait()
 
def aiProcess(command) :
 client = genai.Client(os.getenv('GEMINI_API_KEY'))
 
 response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents= command,
    
 )

 return(response.text)

def processcommand(c):
   print("Received:", c)
   if "open google" in c.lower():
      webbrowser.open("https://google.com")
   elif "open youtube" in c.lower():
      webbrowser.open("https://youtube.com")
   elif "open facebook" in c.lower():
      webbrowser.open("https://facebook.com")
   elif "open instagram" in c.lower():
      webbrowser.open("https://instagram.com")
   elif c.lower().startswith("play"):
    song = c.lower().replace("play", "").strip()
    print("Command:", command)
    print("Song:", song)

    if song in musiclibrary.music:
        webbrowser.open(musiclibrary.music[song])
        speak(f"Playing {song}")
    else:
        print("Song not found")
        speak("Song not found")
        
   elif "news" in c.lower():
    speak("Fetching latest news")

    r = requests.get(
        f"https://newsapi.org/v2/top-headlines?country=in&apiKey={os.getenv('NEWS_API')}"
    )

    if r.status_code == 200:
        data = r.json()
        articles = data.get("articles", [])

        for article in articles[:5]:
            title = article["title"]
            print(title)
            speak(title)
    else:
        speak("Unable to fetch news")

   else:
      output = aiProcess(c)
      speak(output)

if __name__ == "__main__":
    speak("Initializing Alexa....")
    while True:
        # Listen for the wake word "Jarvis"
        # Obtain audio from the microphone
        r = sr.Recognizer()
        

        print("recognizing...")
        try :
           with sr.Microphone(device_index=1) as source:
             print("Listening....")
             r.adjust_for_ambient_noise(source, duration=1)
             audio = r.listen(source, timeout=10, phrase_time_limit=5)
             word =  r.recognize_google(audio)

             print("Heard:", word)

           if "alexa" in word.lower():
            command = word.lower().replace("alexa", "").strip()

            speak("Yes")
            # listen for command
            with sr.Microphone(device_index=1) as source:
             print("Alexa Active....")
             r.adjust_for_ambient_noise(source, duration=1)
             audio = r.listen(source,timeout= 10, phrase_time_limit= 8)
             


             command = r.recognize_google(audio)
             print("Command:", command)
             processcommand(command)

        except Exception as e:
         print("Error:", repr(e))
         traceback.print_exc()
         