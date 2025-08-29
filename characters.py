class GameCharacter:
    def __init__(self, name, class_type, abilities, stamina=100):
        # Character identification and classification
        self.name = name
        self.class_type = class_type

        # Special abilities 
        self.abilities = abilities
        
        # Energy Resource
        self.stamina = stamina
        
    def ability_usage(self, ability_index):
        if self.stamina > 0:
            print(f"{self.name} has {self.stamina} stamina left.")
            # Get ability from index and use it
            ability = self.abilities[ability_index]
            print(f"{self.name} uses {ability}!")
            self.stamina -= 10

    def rest(self, rest_amount):
        """
        Stamina cannot exceed maximum stamina of 100.

        Args:
            rest_amount (int): The amount of stamina to recover.
        """
        self.stamina = min(100, self.stamina + rest_amount)
        print(f"{self.name} rests and recovers {rest_amount} stamina. Total stamina: {self.stamina}")

    def Character_info(self):
        """
        Display character information including name, class, and abilities.
        """
        print(f"Character: {self.name}, Class: {self.class_type}, Abilities: {', '.join(self.abilities)}, Stamina: {self.stamina}")

class Warrior(GameCharacter):
    def __init__(self, name, abilities, weapons, stamina=100):
        super().__init__(name, "Warrior", abilities, stamina)
        self.weapons = weapons

    def equip_weapon(self, weapon_index):
        weapon = self.weapons[weapon_index]
        print(f"{self.name} equips {weapon}!")
        self.stamina -= 5

class Mage(GameCharacter):
    def __init__(self, name, abilities, spells, stamina=100):
        super().__init__(name, "Mage", abilities, stamina)
        self.spells = spells

    def cast_spell(self, spell_index):
        if self.stamina <= 0:
            print(f"{self.name} is too exhausted to cast a spell.")
        else:
            spell = self.spells[spell_index]
            print(f"{self.name} casts {spell}!")
            self.stamina -= 15

conan = Warrior("Conan", ["Rage", "Intimidate"], ["Battle Axe", "War Hammer"])
conan.Character_info()
conan.equip_weapon(1)

gandalf = Mage("Gandalf", ["Staff Strike", "Light"], ["Fireball", "Lightning Bolt"])
gandalf.cast_spell(1)

class Vehicle:
    def move(self):
        pass

class Car(Vehicle):
    def move(self):
        print("Driving")

class Plane(Vehicle):
    def move(self):
        print("Flying")

class Boat(Vehicle):
    def move(self):
        print("Sailing")

vehicles = [Car(), Plane(), Boat()]
for v in vehicles:
    v.move()