class Character:
  def __init__(self,name,health,attack):
    self.name = name
    self.health = health
    self.attack = attack

  def attack_enemy(self):
    print(f'{self.name} attacks with power {self.attack}')


warrior = Character('Thor',100,50)
image = Character("gandalf",80,90)
archer = Character("Archer",80,70)

warrior.attack_enemy()
image.attack_enemy()
archer.attack_enemy()