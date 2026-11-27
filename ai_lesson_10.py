def greeting():
    print("Hello friend")

greeting()
greeting()
greeting()

def greet(name):
    print("Hello", name)

greet("Nazar")
greet("Olena")

def calculate_damage(power):
    damage = power * 2
    return damage

result1 = calculate_damage(100)
print(result1)
result2 = calculate_damage(300)
print(result2)

health = 100
def heal(point):
    global health
    health = health + point
    print("We are health now")
    print("Health", health)

heal(10)
heal(20)


coins = 0

def add_coins(point):
    global coins
    coins = coins + point
    print("Ти зібрав монету!")
    print("Кількість монет:", coins)

add_coins(7)
add_coins(3)

crystals = 10
potions = 0
print("В тебе є 10 кристалів!")

def add_potions():
    global potions
    global crystals
    crystals = crystals - 3
    potions = potions + 1
    print("Ти купив зілля!")
    print("В тебе тепер 7 кристалів!")
    print("Кількість зіль:", potions)


add_potions()
print("Покупка успішна!")

