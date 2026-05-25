import pyttsx3
import speech_recognition as sr
import webbrowser
import pywhatkit
import os
import wikipedia

Assistant =pyttsx3.init('sapi5')
voices = Assistant.getProperty('voices')
Assistant.setProperty('voices',voices[0].id)
Assistant.setProperty('rate',170)

def Speak(audio):
    Assistant.say(audio)
    print(f":{audio}")
    print("")
    Assistant.runAndWait()

def takecommand():

    command = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening....")
        command.pause_threshold = 1
        audio = command.listen(source)

        try:
            print("Recognizing...")
            query = command.recognize_google(audio,language='en-in')
            print(f"You said : {query}")
        
        except Exception as Error:
            return "none"
        
        return query.lower()

def TaskExe():
   
    while True:

        query = takecommand()

        if 'hello' in query:
            Speak("Hello sir, How may i help you")
       
        elif 'how are you' in query:
            Speak("I am fine")
        
        elif 'bye' in query:
            Speak("ok sir,bay")
            break
       
        elif 'youtube search' in query:
            Speak('Ok sir, This is what i found')
            query = query.replace("jarvis","")
            query = query.replace("youtube search","")
            webbrowser.open('https://www.youtube.com/results?search_query='+query)
            Speak("Done sir")
            break
       
        elif 'google search' in query:
            Speak('Ok sir, This is what i found')
            query = query.replace("google search","")
            pywhatkit.search(query)
            Speak("Done sir")
            break
       
        elif 'website' in query:
            Speak("ok sir, This is the website")
            query = query.replace("website","")
            web1 = query.replace("open","")
            web2 = 'https://www.'+ web1 + '.com'
            webbrowser.open(web2)
            Speak("done sir")
            break
        
        elif 'music' in query:
            Speak ("Tell me the name of the song")
            query = query.replace("music","")
            song = takecommand()
            if 'lut gaye' in song:
                os.startfile('C:\\Users\\Shivam\\OneDrive\\Desktop\\Project\\lut gaye.mp3')
            elif 'mask off' in song:
                os.startfile('C:\\Users\\Shivam\\OneDrive\\Desktop\\Project\\Mask Off.mp3')
                break
            elif 'sketch' in song:
                os.startfile('C:\\Users\\Shivam\\OneDrive\\Desktop\\Project\\Sketch.mp3')
                break
            elif 'stranger eyes' in song:
                os.startfile('C:\\Users\\Shivam\\OneDrive\\Desktop\\Project\\STRANGER EYES.mp3')
                break
            elif 'close eyes' in song:
                os.startfile('C:\\Users\\Shivam\\OneDrive\\Desktop\\Project\\CLOSE EYES.mp3')
            else:
                pywhatkit.playonyt(song)
                Speak("Your song has been played, Sir")
                break
        
        elif 'wikipedia' in query:
            Speak("Searching Wikipedia")
            query = query.replace("wikipedia","")
            Wiki = wikipedia.summary(query,2)
            Speak(f"According to wikipedia : {Wiki}")
            
        elif 'defin' in query:
            query = query.replace("defin","")
            defi = wikipedia.summary(query,2)
            Speak(f"The definition is : {defi}")
            
        elif 'facebook' in query:
            Speak("opening facebook")
            webbrowser.open('https://www.facebook.com/facebook/')
            break

        elif 'instagram' in query:
            Speak("Opening instagram")
            webbrowser.open('https://www.instagram.com/instagram/') 
            break

if __name__ == "__main__":
    TaskExe()





