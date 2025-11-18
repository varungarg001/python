# difference between structure(functional) programming and object oriented programming

warrior_name='Thor'
warrior_health=100
warrior_attack=50

mage_name='Gandlaf'
mage_health=90
mage_attack=70

def attack_warrior():
    print(f'maze attack by warrior with health ',mage_health)
    
def attack_mage():
    print(f'warrior attack by mage with health ',warrior_health)
    
    
attack_warrior()
attack_mage()


# this is how we write things in functional programming


class Character():
    def __init__(self,name,health,attack):
        self.name=name
        self.health=health
        self.attack=attack
    
    def attack_enemy(self):
        print(f'{self.name} attack the enemy with health ',self.health)
        


warrior=Character('Thor',60,40)

warrior.attack_enemy()
    