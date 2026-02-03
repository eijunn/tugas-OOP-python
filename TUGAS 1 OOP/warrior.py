from hero import Hero 

class Warrior(Hero):
    def __init__(self, name, level, hp, mana):
        super().__init__(name, level, hp, mana, role="Warrior")
        self.hp = hp 

    def critical(self, target):
        dmg = 80
        print(f"🔥 {self.name} menggunakan: GIGANTIC SLASH!")
        print(f"👹 {target.name} terkena critical {dmg} DMG!")
        target.take_damage(dmg) 

    def take_damage(self, damage):
        if hasattr(self, 'hp'):
            self.hp -= damage
            if self.hp < 0: self.hp = 0
            print(f"🛡️ {self.name} menerima {damage} damage! Sisa HP: {self.hp}")
        else:
            print(f"⚠️ Error: Objek {self.name} tidak memiliki atribut HP!")

    def is_alive(self):
        return self.hp > 0