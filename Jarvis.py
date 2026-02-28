import speech_recognition as sr
import webbrowser
from gtts import gTTS
from playsound import playsound
import os
import MusicLibrary
from google import genai

# pip install pocketsphinx

recognizer = sr.Recognizer()


def speak(text):
    tts = gTTS(text=str(text), lang="en")
    tts.save("temp.mp3")
    playsound("temp.mp3")
    os.remove("temp.mp3")  # clean up temp file

def limit_response(text, max_words=50):
    words = text.split()
    if len(words) > max_words:
        words = words[:max_words]
    return " ".join(words)

def aiProcess(command):
    # Your new Gemini API key
    api_key = "ENTER_YOUR_GEMINI_API_KEY"

    # Create client
    client = genai.Client(api_key=api_key)

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=command
    )

    # Print AI response
    return response.text

def processCommand(c):
    if "open google" in c.lower():
        webbrowser.open("https://google.com")

    elif "open facebook" in c.lower():
        webbrowser.open("https://facebook.com")
    elif "open youtube" in c.lower():
        webbrowser.open("https://youtube.com")
    elif c.lower().startswith("play"):
        song = c.lower()[5:].replace(" ", "")
        if song in MusicLibrary.music:
            webbrowser.open(MusicLibrary.music[song])
        else:
            speak("Song not found in library")

    else:
        output = aiProcess(c)
        short_output = limit_response(output, max_words=50)  # shorten it
        speak(short_output)

if __name__ == "__main__":
    speak("Initializing Jarvis....")
    while True:
        # Listen for the wake word "Jarvis"
        # obtain audio from the microphone
        r = sr.Recognizer()

        print("recognizing...")
        try:
            with sr.Microphone() as source:
                recognizer.adjust_for_ambient_noise(source, duration=1)
                print("Listening...")
                audio = r.listen(source)
            word = r.recognize_google(audio)
            if(word.lower() == "jarvis"):
                speak("Yes")
                # Listen for command
                with sr.Microphone() as source:
                    print("Jarvis Active...")
                    audio = r.listen(source)
                    command = r.recognize_google(audio)

                    processCommand(command)

        except Exception as e:
            print("Error; {0}".format(e))