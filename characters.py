import random

class Character: # for both heroes and monsters
    def __init__(self, name, max_hp, attack_power):
        self.name = name
        self.max_hp = max_hp
        self.hp = max_hp # initial health must be full
        self.attack_power = attack_power

    def is_alive(self):
        return self.hp > 0 # checks whether self.hp is greater than 0. Returns True if alive, False if defeated

    def take_damage(self, amount):
        self.hp = max(0, self.hp - amount) # prevents HP from ever dropping into negative numbers

    def basic_attack(self, target):
        damage = random.randint(self.attack_power - 3, self.attack_power + 3)
        damage = max(1, damage) # attack always deals at least 1 damage
        target.take_damage(damage) # reduce the opponent's HP
        return damage #the combat screen can print how hard you hit

class Player(Character): # hero Blueprint
    def __init__(self, name, max_hp, attack_power, role):
        super().__init__(name, max_hp, attack_power)
        self.role = role
        self.potions = 3
        self.special_charges = 2
        self.wins = 0

    def heal(self):
        if self.potions <= 0:
            return 0
        self.potions -= 1
        heal_amount = 30
        old_hp = self.hp
        self.hp = min(self.max_hp, self.hp + heal_amount) # cannot heal past maximum HP
        return self.hp - old_hp

    def special_attack(self, target):
        return self.basic_attack(target)

class Warrior(Player):
    def __init__(self, name):
        super().__init__(name, max_hp=120, attack_power=16, role="Warrior")

    def special_attack(self, target): # power strike: heavy physical damage with a small chance to miss
        self.special_charges -= 1
        if random.random() < 0.2:
            return 0  # missed
        damage = random.randint(24, 34)
        target.take_damage(damage) # reduce the opponent's HP
        return damage

class Mage(Player):
    def __init__(self, name):
        super().__init__(name, max_hp=90, attack_power=14, role="Mage")

    def special_attack(self, target):
        self.special_charges -= 1
        damage = random.randint(22, 30)
        target.take_damage(damage)
        return damage

class Enemy(Character):
    def __init__(self, name, max_hp, attack_power):
        super().__init__(name, max_hp, attack_power)

    def take_turn(self, target): # 80% normal attack, 20% heavy critical strike.
        if random.random() < 0.2:
            damage = int(self.attack_power * 1.5)
            target.take_damage(damage)
            return "heavy", damage
        damage = self.basic_attack(target)
        return "normal", damage