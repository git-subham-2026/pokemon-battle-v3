from pokemon import Pokemon
from item import Item
from item import item_database
from pokemon import pokemon_database
from pokemon import player_pokemon_list
from pokemon import enemy_pokemon_list
from battle import battle
import random

enemy = random.choice(enemy_pokemon_list)
enemy_pokemon = Pokemon(enemy, pokemon_database[enemy])
potion = Item("potion", item_database["potion"])

print("Welcome to Pokemon Battle V3")
while True:
    print("You have to defeat", enemy, ". Your available Pokemon are : ", player_pokemon_list)
    selection = input("Choose your Pokemon! : ").lower()
    if selection in player_pokemon_list:
        print("Great choice")
        break
    else:
        print("You can only choose between the given options")

player_pokemon = Pokemon(selection, pokemon_database[selection])

battle(player_pokemon, enemy_pokemon, potion)