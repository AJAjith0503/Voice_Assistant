# voice_assistant_pro/tasks/amazon_search.py

import webbrowser
from main import speak

def search_amazon(query):
    try:
        if "search for" in query and "on amazon" in query:
            item = query.split("search for")[-1].split("on amazon")[0].strip()
            if item:
                speak(f"Searching for {item} on Amazon.")
                url = f"https://www.amazon.in/s?k={item.replace(' ', '+')}"
                webbrowser.open(url)
            else:
                speak("Sorry, I couldn't identify the item to search on Amazon.")
        else:
            speak("This command does not match Amazon search pattern.")
    except Exception as e:
        speak("Something went wrong while searching Amazon.")
        print(e)
