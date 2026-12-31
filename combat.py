import random

def start_combat(player, enemy, ecosystem, room):
    print("\n========== COMBAT ==========")
    print(f"A wild {enemy.name} approaches!")
    rest_count = 0

    while player.health > 0 and enemy.is_alive():
        print("\n----------- BATTLE STATUS ----------")
        print(f"{player.name}: {player.health}/{player.max_health} HP")
        print(f"{player.name}: {player.stamina}/{player.max_stamina} Stamina")
        print(f"{enemy.name}: {enemy.health} HP")

        print("\n1. Basic Attack (8 stamina)")
        print("2. Heavy Attack (18 stamina)")
        print("3. Use Health Potion")
        print("4. Use Energy Food")
        print("5. Escape (15 stamina)")
        print("6. Rest (recover 30 stamina)")

        choice = input("\nChoose your action: ").strip()
        player_turn = False

        if choice == "1":
            if player.use_stamina(8):
                enemy.take_damage(player.attack)
                print(f"You attacked {enemy.name}!")
                player_turn = True

        elif choice == "2":
            if player.use_stamina(18):
                enemy.take_damage(player.attack * 2)
                print(f"You used a heavy attack on {enemy.name}!")
                player_turn = True

        elif choice == "3":
            if player.use_item("Health Potion"):
                player_turn = True

        elif choice == "4":
            if player.use_item("Energy Food"):
                player_turn = True

        elif choice == "5":
            if player.use_stamina(15):
                if random.random() < 0.5:
                    print("You escaped!!")
                    return "escaped"
                else:
                    print("You failed to escape!")
                    player_turn = True

        elif choice == "6":
            if player.stamina < player.max_stamina:
                player.rest()
                rest_count += 1
                print(f"Rest count: {rest_count}")
                print("You rested and recovered 30 stamina!")
                player_turn = True

            else:
                print("Your stamina is already full")

        else:
            print("Invalid choice!")
            continue

        if not player_turn:
            continue

        if not enemy.is_alive():
            break

        print(f"\n{enemy.name} attacks!")
        enemy_damage = enemy.attack

        if rest_count == 2:
            enemy_damage += 3
            print(f"{enemy.name} becomes more aggressive!!")

        elif rest_count == 3:
            enemy_damage += 6
            print(f"{enemy.name} prepares a brutal strike!!!!")

        elif rest_count >= 4:
            enemy_damage += 10
            print(f"{enemy.name} unleashes a devasting attack!!!!!!!")

        player.take_damage(enemy_damage)
        print(f"You are hurt! Current HP: {player.health}")

    if player.health <= 0:
        print("\nYou have been defeated!")
        return "defeat"

    print(f"\nYou defeated {enemy.name}!")

    reward = enemy.experience_reward
    player.gain_experience(reward)

    print(f"You earned {reward} XP!")

    if ecosystem is not None and room is not None:
        ecosystem.remove_creature(room, enemy)
    return "victory"

