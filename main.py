from characters import Warrior, Mage, Enemy
from battle import run_battle
from save_manager import save_score, display_leaderboard

def create_hero():
    name = input("\nEnter your hero's name: ").strip()
    while not name:
        name = input("Name cannot be empty. Enter your hero's name: ").strip()

    print("\nChoose your class:")
    print("  1. Warrior (High HP: 120, Heavy Strike with 80% accuracy)")
    print("  2. Mage    (Lower HP: 90, Guaranteed Fireball magic)")

    choice = input("Enter 1 or 2: ").strip()
    while choice not in ["1", "2"]:
        choice = input("Invalid choice. Enter 1 or 2: ").strip()

    if choice == "1":
        return Warrior(name)
    return Mage(name)

def start_adventure():
    hero = create_hero()
    enemies = [
        Enemy("Goblin Scout", max_hp=55, attack_power=10),
        Enemy("Skeleton Knight", max_hp=85, attack_power=14),
        Enemy("Shadow Dragon", max_hp=120, attack_power=18),
    ]
    for wave, enemy in enumerate(enemies, start=1):
        print(f"\n>>> WAVE {wave} OF {len(enemies)} <<<")
        won = run_battle(hero, enemy)
        if not won:
            break

        # Rest bonus between waves (if not the final boss)
        if wave < len(enemies):
            hero.hp = min(hero.max_hp, hero.hp + 25)
            hero.special_charges += 1
            print(f"\nYou rest by the campfire: +25 HP and +1 Special Charge!")
    else:
        print(f"\nCONGRATULATIONS! {hero.name} conquered all {len(enemies)} waves!")

    save_score(hero.name, hero.role, hero.wins)
    print("Your run has been saved to the Hall of Heroes.")

def main():
    print("Welcome to the Turn-Based Text RPG Battle Simulator!")

    while True:
        print("\n=== MAIN MENU ===")
        print("1. Start New Adventure")
        print("2. View Hall of Heroes")
        print("3. Quit")
        choice = input("Choose an option (1-3): ").strip()

        if choice == "1":
            start_adventure()
        elif choice == "2":
            display_leaderboard()
        elif choice == "3":
            print("Thanks for playing! Goodbye.")
            break
        else:
            print("Invalid option. Please choose 1, 2, or 3.")

if __name__ == "__main__":
    main()