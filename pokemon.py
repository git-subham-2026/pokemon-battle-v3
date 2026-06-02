import random
pokemon_database = {
    "pikachu": {
        "moves": {
            "thunderbolt": [15, 23],
            "quick attack": [17, 20]
        },
        "hp": 100,
        "type": "electric"
    },

    "charizard": {
        "moves": {
            "flamethrower": [15, 22],
            "dragon claw": [18, 20]
        },
        "hp": 110,
        "type": "fire"
    },

    "blastoise": {
        "moves": {
            "water gun": [18, 20],
            "hydro pump": [15, 22]
        },
        "hp": 120,
        "type": "water"
    },

    "gengar": {
        "moves": {
            "shadow ball": [18, 25],
            "night shade": [15, 22]
        },
        "hp": 95,
        "type": "ghost"
    },

    "venusaur": {
        "moves": {
            "vine whip": [16, 22],
            "solar beam": [20, 28]
        },
        "hp": 115,
        "type": "grass"
    },

    "dragonite": {
        "moves": {
            "dragon breath": [18, 24],
            "hyper beam": [22, 30]
        },
        "hp": 130,
        "type": "dragon"
    },

    "gyarados": {
    "moves": {
        "waterfall": [20, 28],
        "hydro pump": [22, 30]
    },
    "hp": 125,
    "type": "water"
    },

    "arcanine": {
        "moves": {
            "flame wheel": [18, 24],
            "fire blast": [22, 30]
        },
        "hp": 115,
        "type": "fire"
    },

    "tyranitar": {
        "moves": {
            "stone edge": [22, 30],
            "crunch": [18, 26]
        },
        "hp": 140,
        "type": "rock"
    },

    "lucario": {
        "moves": {
            "aura sphere": [20, 28],
            "bullet punch": [16, 22]
        },
        "hp": 110,
        "type": "fighting"
    },

    "salamence": {
        "moves": {
            "dragon claw": [20, 28],
            "fly": [18, 25]
        },
        "hp": 130,
        "type": "dragon"
    }
}

player_pokemon_list = ["pikachu", "blastoise", "gengar", "venusaur", "dragonite"]
enemy_pokemon_list = ["charizard", "gyarados", "arcanine", "tyranitar", "lucario", "salamence"]
class Pokemon:
    def __init__(self, name, pokemon_data):
        self.name = name
        self.moves = pokemon_data["moves"]
        self.hp = pokemon_data["hp"]
        self.type = pokemon_data["type"]
    
    def attack(self, enemy, move):
        print(self.name, "used", move)
        damage = random.randint(self.moves[move][0], self.moves[move][1])
        if random.randint(1,10) == 1:
            damage *= 1.5
            print("Critical Hit!")
        enemy.hp -= int(damage)
        if enemy.hp <= 0:
            print(enemy.name, "fainted!")
        else:
            print(enemy.name, "has", enemy.hp, "left!")
