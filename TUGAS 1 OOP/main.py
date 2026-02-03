from mage import Mage
from warrior import Warrior
from archer import Archer
from assasin import Assasin
from monster import Monster

print('== SUMMON SEMUA HERO ==')
ruby = Warrior("Ruby", 80, 10000, 100)
floryn = Mage("Floryn", 85, 100, 100)
layla = Archer("Layla", 80, 100, 100)
hayabusa = Assasin("Hayabusa", 83, 100, 100)

print('\n== SUMMON MONSTER ==')
naga = Monster("Naga koplo", 100, 1000, 1000, 1000)

print('== MULAI GUILD PARTY ==')
guild_party = [
    ruby,
    floryn,
    layla,
    hayabusa
]
print(f"Komandan: 'Pasukan siap!'")
print(f"Total {len(guild_party)} pahlawan")

print("\n⚔️ --- RAID DIMULAI --- ⚔️\n")


running = True
while running:
    print(naga)
    print("1. Attack, 2. Heal, 3. Exit, 4. MONSTER menyerang")    
    aksi = int(input(">> Pilih Aksi :"))
    if aksi == 1:
        dmg = 10
        for party in guild_party:
            party.attack(naga)
            naga.take_damage(dmg)

        # cek jika hp 0 = akhir permainan
        if (naga.hp == 0):
            print("Monster sudah mati!")
            running = False
    elif aksi == 2:
        alok.heal(10)
        # boleh yg lain heal jg ntar
        # ...
    elif aksi == 3:
        print("Game Berakhir, Bye bye!")
        running = False

    elif aksi == 4:
        print("🚨 NAGA KOPLO MENGAMUK!")
        # Monster menyerang salah satu hero, misal Ruby
        naga.attack(ruby) 
        print(ruby)
   
        if not ruby.is_alive():
            print(f"💀 {ruby.name} telah gugur!")
        




