import random

def battle(pokemon1, pokemon2, potion):
    def player_turn():
        print("its", pokemon1.name, "'s turn!")
        while True:
            menu = input("'attack', 'potion' : ").lower()
            if menu == "attack":
                print(list(pokemon1.moves.keys()))
                while True:
                    player_move_selection = input("choose one move : ").lower()
                    if player_move_selection in pokemon1.moves:
                        break
                    else:
                        print("there is no such move as ", player_move_selection)
                        print(list(pokemon1.moves.keys()))
                pokemon1.attack(pokemon2, player_move_selection)
                if pokemon2.hp <= 0:
                    print(pokemon1.name, "is the winner!")
                    return True
                break
            elif menu == "potion":
                potion.use(pokemon1)
                break
            else:
                print("You can only choose between two menu options")

    def enemy_turn():
        print("its", pokemon2.name, "'s turn!")
        if pokemon2.hp < 15:
            potion.use(pokemon2)
        else:
            enemy_moves_in_list = list(pokemon2.moves.keys())
            enemy_moves = random.choice(enemy_moves_in_list)
            pokemon2.attack(pokemon1, enemy_moves)
            if pokemon1.hp <= 0:
                print(pokemon2.name, "is the winner!")
                return True

    while True:
        toss = random.choice(["heads", "tails"])
        user_toss = input("Choose between 'heads' and 'tails' : ").lower()
        if user_toss in ["heads", "tails"]:
            while pokemon2.hp > 0 and pokemon1.hp > 0:
                if user_toss == toss:
                    print("You won the toss!")
                    if player_turn():
                        break
                    if enemy_turn():
                        break
                else:
                    print("Enemy won the toss!")
                    if enemy_turn():
                        break
                    if player_turn():
                        break
            break
        else:
            print("You can only choose between 'heads' or 'tails'.")