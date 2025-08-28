class GameCaharacter:
    def __init__(self, name, class_type, abilities, stamina=100):

        # Character identification and classification
        self.name = name
        self.class_type = class_type

        # Special abilities 
        self.abilities = abilities
        
        # Energy Resource
        self.stamina = stamina
        
        def ability_usage(self, ability_index):
            if ability_index < len(self.abilities):
                ability = self.abilities[ability_index]
                print(f"{self.name} uses {ability}!")
                self.stamina -= 10
