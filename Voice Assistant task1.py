import pyttsx3
import datetime
import webbrowser


# Text to Speech
engine = pyttsx3.init()
engine.setProperty("rate", 150)


def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()



# Time
def tell_time():
    current_time = datetime.datetime.now().strftime("%I:%M %p")
    speak("The current time is " + current_time)



# Date
def tell_date():
    current_date = datetime.datetime.now().strftime("%A %d %B %Y")
    speak("Today's date is " + current_date)



# Search
def search_web(topic):
    url = "https://www.google.com/search?q=" + topic.replace(" ", "+")
    webbrowser.open(url)
    speak("Searching for " + topic)



# Main Assistant

def assistant():

    speak("Hello! I am your AI voice assistant. How can I help you?")


    while True:

        command = input("You: ").lower()


        if "hello" in command or "hi" in command:

            speak("Hello! Nice to meet you.")



        elif "time" in command:

            tell_time()



        elif "date" in command:

            tell_date()



        elif "search" in command:

            topic = command.replace("search", "")
            search_web(topic)



        elif "stop" in command or "exit" in command:

            speak("Goodbye! Have a nice day.")
            break



        else:

            speak("Sorry, I did not understand. Please try again.")



assistant()