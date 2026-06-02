item_database = {
    "potion": {
        "heal": 20,
    },

    "super potion": {
        "heal": 50,
    }
}

class Item:
    def __init__(self, name, item_data):
        self.name = name
        self.heal = item_data["heal"]

    def use(self, pokemon):
        print(pokemon.name, "used", self.name)
        pokemon.hp += self.heal
        print(pokemon.name, "has restored", self.heal, "hp")
        print(pokemon.name, "has", pokemon.hp, "hp left")