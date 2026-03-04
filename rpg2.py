import random
import time

# ==============================
# PLAYER
# ==============================

class Player:
    def __init__(self, name):
        self.name = name
        self.level = 1
        self.max_hp = 150
        self.hp = 150
        self.attack = 15
        self.gold = 100
        self.xp = 0
        self.weapon_bonus = 0

        # Resources
        self.food = 0
        self.iron = 0
        self.gems = 0

        # Position
        self.x = 0
        self.y = 0

    def total_attack(self):
        return self.attack + self.weapon_bonus

    def gain_xp(self, amount):
        self.xp += amount
        if self.xp >= self.level * 100:
            self.level += 1
            self.max_hp += 25
            self.attack += 5
            self.hp = self.max_hp
            self.xp = 0
            print("\n🔥 LEVEL UP!")

# ==============================
# ENEMIES
# ==============================

def generate_enemy(zone_level):
    names = ["Goblin","Orc","Troll","Bandit","Skeleton","Beast"]
    name = random.choice(names)
    hp = random.randint(60,100) + zone_level * 20
    attack = random.randint(10,20) + zone_level * 5
    xp = 50 + zone_level * 20
    return {"name": name, "hp": hp, "attack": attack, "xp": xp}

def generate_boss(zone_level):
    names = ["Dragon","Demon King","Ancient Golem","Shadow Lord"]
    name = random.choice(names)
    hp = 300 + zone_level * 100
    attack = 30 + zone_level * 10
    xp = 300
    return {"name": name, "hp": hp, "attack": attack, "xp": xp}

# ==============================
# BATTLE SYSTEM
# ==============================

def battle(player, enemy):
    print(f"\n⚔️ You encounter {enemy['name']}!")

    enemy_hp = enemy["hp"]

    while enemy_hp > 0 and player.hp > 0:
        print(f"\nYour HP: {player.hp} | Enemy HP: {enemy_hp}")
        print("1. Attack")
        print("2. Use Food (+30 HP)")
        print("3. Run")

        choice = input("> ")

        if choice == "1":
            dmg = random.randint(player.total_attack()-5, player.total_attack()+5)
            enemy_hp -= dmg
            print(f"You dealt {dmg} damage!")

        elif choice == "2":
            if player.food > 0:
                player.hp += 30
                player.food -= 1
                print("You restored 30 HP!")
            else:
                print("No food!")

        elif choice == "3":
            print("You ran away!")
            return

        if enemy_hp > 0:
            dmg = random.randint(enemy["attack"]-5, enemy["attack"]+5)
            player.hp -= dmg
            print(f"The enemy hits you for {dmg}")

    if player.hp > 0:
        print("🏆 You won!")
        player.gold += random.randint(20,80)
        player.gain_xp(enemy["xp"])
    else:
        print("💀 You died. Game Over.")
        exit()

# ==============================
# FARMING
# ==============================

def farm(player):
    print("\n🌾 Farming...")
    time.sleep(1)
    amount = random.randint(1,5)
    player.food += amount
    print(f"You gathered {amount} food.")

# ==============================
# MINING
# ==============================

def mine(player):
    print("\n⛏️ Mining...")
    time.sleep(1)
    iron = random.randint(0,3)
    gems = random.randint(0,1)

    player.iron += iron
    player.gems += gems

    print(f"You found {iron} iron and {gems} gems.")

# ==============================
# SHOPS
# ==============================

def weapon_shop(player):
    print("\n🗡️ Weapon Shop")
    print("1. Iron Sword (+5 attack) - 50 gold")
    print("2. Steel Blade (+10 attack) - 120 gold")
    choice = input("> ")

    if choice == "1" and player.gold >= 50:
        player.gold -= 50
        player.weapon_bonus += 5
        print("Weapon upgraded!")
    elif choice == "2" and player.gold >= 120:
        player.gold -= 120
        player.weapon_bonus += 10
        print("Weapon upgraded!")
    else:
        print("Not enough gold!")

def resource_shop(player):
    print("\n🏪 Resource Trader")
    print("1. Sell 1 Iron = 15 gold")
    print("2. Sell 1 Gem = 50 gold")
    choice = input("> ")

    if choice == "1" and player.iron > 0:
        player.iron -= 1
        player.gold += 15
        print("Sold iron!")
    elif choice == "2" and player.gems > 0:
        player.gems -= 1
        player.gold += 50
        print("Sold gem!")
    else:
        print("Nothing to sell!")

# ==============================
# WORLD MAP
# ==============================

def world(player):
    while True:
        print("\n==========================")
        print(f"Location: ({player.x},{player.y})")
        print(f"HP: {player.hp} | Gold: {player.gold}")
        print(f"Food: {player.food} | Iron: {player.iron} | Gems: {player.gems}")
        print("==========================")

        print("WASD = Move")
        print("farm = Farm")
        print("mine = Mine")
        print("shop = Weapon Shop")
        print("trade = Resource Shop")
        print("quit = Exit")

        cmd = input("> ")

        if cmd == "w": player.y += 1
        elif cmd == "s": player.y -= 1
        elif cmd == "a": player.x -= 1
        elif cmd == "d": player.x += 1
        elif cmd == "farm": farm(player)
        elif cmd == "mine": mine(player)
        elif cmd == "shop": weapon_shop(player)
        elif cmd == "trade": resource_shop(player)
        elif cmd == "quit": break

        # Random Events
        event = random.random()

        if event < 0.35:
            zone_level = abs(player.x + player.y) // 5
            enemy = generate_enemy(zone_level)
            battle(player, enemy)

        if event < 0.05:
            print("\n👑 KINGDOM BOSS APPEARS!")
            zone_level = abs(player.x + player.y) // 5
            boss = generate_boss(zone_level)
            battle(player, boss)

# ==============================
# START GAME
# ==============================

def game():
    print("🔥 MASSIVE TEXT RPG 🔥")
    name = input("Enter your hero name: ")
    player = Player(name)
    world(player)

game()