from termcolor import colored
from pyfiglet import figlet_format
from random import choice
import requests


title = "LAME PUNS 2020"
ascii_art = figlet_format(title)
colored_ascii = colored(ascii_art, color = "cyan")
print(colored_ascii)

url = "https://icanhazdadjoke.com/search"
topic = input("Let me tell you a joke! Give me a topic: ")
res = requests.get(
    url,
    headers = {"Accept" : "application/json"},
    params = {"term":topic} 
).json()


total_jokes = res["total_jokes"]
if not total_jokes:
    print(f"Sorry, I don't have any jokes about {topic}! Please try again.")
elif total_jokes == 1:
    print(f"I've got one joke about {topic}. Here it is:" )
    print(res["results"][0]["joke"])
else:
    print(f"I've got {total_jokes} jokes about {topic}. Here's one:")
    print(choice(res["results"])["joke"])