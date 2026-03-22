import random

# initial attributes
hero_hp = 100
potions = 3
villain_hp = 120

print("=" * 40)
new_game = input("Enter 1 or 2:\n1. Start Game\n2. Exit\n")

if new_game != "1" and new_game != "2":
    print("Please enter a valid number.")

print("=" * 40)

if new_game == "1":
    hero = input("Enter Hero name: ")
    villain = input("Enter Villain name: ")

    print("-" * 40)
    print(f"Hero: {hero} V.S Villain: {villain}")
    print("-" * 40)

    input("Loading new game... (PRESS ENTER)")

    # 🔥 BAR FUNCTION
    def bar(hp):
        return "♡" * (hp // 5)

    # 🔁 MAIN LOOP
    playing = True

    while playing == True:

        print("\n--- ●HEALTH● ---")
        print(f"{hero}: {hero_hp} [{bar(hero_hp)}]")
        print(f"{villain}: {villain_hp} [{bar(villain_hp)}]")

        # ⚔️ PLAYER TURN
        valid_turn = False

        while valid_turn == False:
            print("\n1. Attack")
            print("2. Heal")
            print("3. Special ability")

            option = input("Choose: ")

            if option == "1":
                damage = random.randint(10, 25)
                villain_hp -= damage
                print(f"You attacked and dealt {damage}")
                valid_turn = True

            elif option == "2":
                if potions > 0:
                    hero_hp += 20
                    potions -= 1
                    print("You healed 20 HP")
                    valid_turn = True
                else:
                    print("You have no potions")

            elif option == "3":
                if random.random() < 0.5:
                    print("Special ability failed")
                else:
                    damage = random.randint(30, 50)
                    villain_hp -= damage
                    print(f"Ability dealt {damage}")
                valid_turn = True

            else:
                print("Invalid option")

        # 🧨 CHECK IF GAME ENDED
        if hero_hp <= 0 or villain_hp <= 0:
            playing = False
        else:
            # ☠️ ENEMY TURN
            damage = random.randint(15, 20)
            hero_hp -= damage
            print(f"The villain dealt {damage} to you")

            if hero_hp <= 0 or villain_hp <= 0:
                playing = False

    # 🏁 END
    print("\n--- RESULT ---")
    if hero_hp > 0:
        print("You won")
    else:
        print("You lost")

elif new_game == "2":
    print("Exiting...")