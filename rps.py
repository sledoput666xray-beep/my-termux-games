import random

items = {"1": "Камень", "2": "Ножницы", "3": "Бумага"}
wins, losses = 0, 0

print("Игра «Камень, ножницы, бумага»!")

while True:
    print("\n1 — Камень | 2 — Ножницы | 3 — Бумага | 0 — Выход")
    user = input("Твой ход: ")

    if user == "0":
        print(f"\nИгра окончена! Итоговый счёт — Ты: {wins} | Компьютер: {losses}")
        break
    if user not in items:
        print("Введи 1, 2, 3 или 0.")
        continue

    comp = random.choice(["1", "2", "3"])
    print(f"Ты выбрал: {items[user]} | Компьютер выбрал: {items[comp]}")

    if user == comp:
        print("Ничья!")
    elif (user == "1" and comp == "2") or (user == "2" and comp == "3") or (user == "3" and comp == "1"):
        print("Ты победил в этом раунде!")
        wins += 1
    else:
        print("Компьютер победил в этом раунде!")
        losses += 1

    print(f"Счёт — Ты: {wins} | Компьютер: {losses}")
