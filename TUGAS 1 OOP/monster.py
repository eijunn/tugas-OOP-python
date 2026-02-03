class Monster:
    def __init__(self, name, level, hp, mana, max_hp):
        self.name = name
        self.level = level
        self.hp = hp
        self.max_hp = max_hp
        self.mana = mana
        self.is_rage = False
        print(f"✨ Monster {self.name} telah di-summon!")

    def __str__(self):
      
        bar_total = 10
        bar_isi = int((self.hp / self.max_hp) * bar_total)
        display_bar = "█" * bar_isi + "-" * (bar_total - bar_isi)
        
        status = "🟢 ALIVE" if self.hp > 0 else "💀 DEAD"
        rage_status = " 🔥 [RAGE]" if self.is_rage else ""

        return (f"\n{'='*30}\n"
                f"👾 {self.name} {rage_status}\n"
                f"📊 HP    : [{display_bar}] {self.hp}/{self.max_hp}\n"
                f"⚔️  Level : {self.level} | Status: {status}\n"
                f"{'='*30}")

    def take_damage(self, damage):
        self.hp -= damage
        if self.hp < 0: self.hp = 0
        print(f"💥 {self.name} terkena {damage} damage!")
        
        # Cek Rage Mode cihuyyy 
        if self.hp > 0 and self.hp <= (self.max_hp / 2) and not self.is_rage:
            self.is_rage = True
            print(f"\n🔥 [EVENT] {self.name} MENGAAMOKKK!!! DAMAGE x2!")

    def attack(self, target):
        if self.hp <= 0:
            print(f"💤 {self.name} sudah tumbang!")
            return

        damage = self.level * 10
        if self.is_rage:
            damage *= 2
            print(f"👹 {self.name} menyerang dengan kekuatan penuh!")
        
        print(f"⚔️  {self.name} menghantam {target.name} sebesar {damage}!")
        target.take_damage(damage)