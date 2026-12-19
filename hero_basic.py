# Крок 1: перший клас Hero
class Hero:
    def __init__(self, name, hero_class, hp, attack):
        self.name = name
        self.hero_class = hero_class
        self.hp = hp
        self.attack = attack

    def say_hello(self):
        print(f"Я {self.name}, {self.hero_class}. HP: {self.hp}, Attack: {self.attack}")

nova = Hero("Nova", "Маг", 80, 14)
byte = Hero("Byte", "Воїн", 120, 11)
lev = Hero("Lev", "Воїн", 130, 20)
nova.say_hello()
byte.say_hello()
lev.say_hello()