def display_status(player, enemy):
    print("\n" + "=" * 42)
    print(f"{player.name} ({player.role}) | HP: {player.hp}/{player.max_hp} "
          f"| Potions: {player.potions} | Specials: {player.special_charges}")
    print(f"{enemy.name} (Enemy) | HP: {enemy.hp}/{enemy.max_hp}")
    print("=" * 42)

def run_battle(player, enemy):
    print(f"\nA wild {enemy.name} appears!")

    while player.is_alive() and enemy.is_alive():
        display_status(player, enemy)

        # Player's turn (repeat until a valid action is performed)
        while True:
            print("Choose your action:")
            print("  1. Basic Attack")
            print(f"  2. Special Attack ({player.special_charges} left)")
            print(f"  3. Drink Potion ({player.potions} left)")
            choice = input("Enter 1, 2, or 3: ").strip()

            if choice == "1":
                dmg = player.basic_attack(enemy)
                print(f"You attack {enemy.name} for {dmg} damage!")
                break
            elif choice == "2":
                if player.special_charges <= 0:
                    print("No special charges left! Pick another action.")
                    continue
                dmg = player.special_attack(enemy)
                if dmg == 0:
                    print("Your Power Strike missed!")
                else:
                    print(f"Your special attack hits {enemy.name} for {dmg} damage!")
                break
            elif choice == "3":
                if player.potions <= 0:
                    print("You have no potions left! Pick another action.")
                    continue
                healed = player.heal()
                print(f"You drink a potion and recover {healed} HP!")
                break
            else:
                print("Invalid input. Please enter 1, 2, or 3.")

        # Check if enemy was defeated before letting it counterattack
        if not enemy.is_alive():
            print(f"\nVictory! You defeated {enemy.name}!")
            player.wins += 1
            return True

        # Enemy's turn
        attack_type, enemy_dmg = enemy.take_turn(player)
        if attack_type == "heavy":
            print(f"{enemy.name} unleashes a CRITICAL strike for {enemy_dmg} damage!")
        else:
            print(f"{enemy.name} attacks you for {enemy_dmg} damage!")

    print(f"\nDefeat! {player.name} was felled by {enemy.name}...")
    return False