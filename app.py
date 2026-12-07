import json
## Open the JSON file of pokemon data
pokedex = open("./pokedex.json", encoding="utf8")
moves = open("./moves.json", encoding="utf8")
types = open("./types.json", encoding="utf8")
items = open("./items.json", encoding="utf8")
## create variable "data" that represents the enitre pokedex list
data = json.load(pokedex)
tada = json.load(moves)
atad = json.load(types)
adat = json.load(items)
# Create a function that will take the data from the JSON file and you will iterate through the list of pokemon and print each pokemons name.
def startmon(x, y):
    for i in range(x, y):
        print(data[i])
startmon(0, len(data))
# Add a language choice feature and print the pokemons name based on the user input
def english(x, y):
    for i in range(x, y):
        print(data[i]["name"]['english'])

def japanese(x, y):
    for i in range(x, y):
        print(data[i]["name"]['japanese'])

def chinese(x, y):
    for i in range(x, y):
        print(data[i]["name"]['chinese'])

def french(x, y):
    for i in range(x, y):
        print(data[i]["name"]['french'])

choicemon = str(input("Would you like to see the names of the pokemon in English, Chinese, Japanese, or French? Capitalize the first letter only. "))
if choicemon == "English":
    english(0, len(data))
if choicemon == "Chinese":
    chinese(0, len(data))
if choicemon == "Japanese":
    japanese(0, len(data))
if choicemon == "French":
    french(0, len(data))
# Develop a function that creates a new list of pokemon based on the type the user searched for. If no pokemon was found of that type inform the user
nothing = []
nothing_again = []
typemon = str(input("What type of pokemon would you like to see? Capitalize the first letter only. Type Please if you want to see the types. "))
def elememon(x, y):
    for item in range(x, y):
            if typemon in data[item]["type"]:
                nothing.append(data[item]["name"]['english'])
                print(data[item]["name"]['english'])
    if nothing == []:
        print("No pokemon was found. ")

def elememon_again(x, y):
    for item in range(x, y):
            if typemon_again in data[item]["type"]:
                nothing_again.append(data[item]["name"]['english'])
                nothing.append(".")
                print(data[item]["name"]['english'])
    if nothing_again == []:
        print("No pokemon was found. ")

def pleasemon(x, y):
    for i in range(x, y):
        print(atad[i]["english"])

if typemon == "Please":
    pleasemon(0, len(atad))
    typemon_again = str(input("What type of pokemon would you like to see? Capitalize the first letter only. "))
    elememon_again(0, len(data)) 


elememon(0, len(data))
#Develop a function to find all pokemon matching the name the user searched for. Ex. if "Char" return Charmander, Charmeleon and Charizard. Make the user aware if no pokemon was found. 
import re
searchmon = str(input("Search the name or part of the name of pokemon you want to see. Capitalize the first letter only. "))
def findmon(x):
    something = re.escape(x)
    matches = [item["name"]["english"]
               for item in data
            if re.search(something, item["name"]["english"])]
    return matches

resultmon = findmon(searchmon)
if resultmon:
    print(', '.join(map(str, resultmon)))
else:
    print("No pokemon was found. ")

#Based on user input, show all moves that a pokemon could learn based on their type. For example, if Charizard is fire/fyling, show all fire and flying moves. HINT import the moves.json file too!
namemon = []
fullmon = str(input("Put the full name of a pokemon you would like to see the possible moves of. "))
def movemon(x, y):
    for item in range(x, y):
        if fullmon == data[item]["name"]['english']:
            for i in range(0, len(tada)):
                    if tada[i]['type'] in data[item]['type']:
                        namemon.append(tada[i]['ename'])
            print(f"Because the type of {data[item]['name']['english']} is {', '.join(map(str, data[item]['type']))}, its possible moves are {', '.join(map(str, namemon))}. ")
    if namemon == []:
        print("No pokemon was found. ") 
movemon(0, len(data))
