import random

print("Выбери уровень сложности:")
print("1 — Лёгкий (от 1 до 50, 10 жизней)")
print("2 — Средний (от 1 до 100, 7 жизней)")
print("3 — Сложный (от 1 до 500, 8 жизней)")

level = input("Введи 1, 2 или 3: ")

if level == "1":
    max_num, lives = 50, 10
elif level == "3":
    max_num, lives = 500, 8
else:
    max_num, lives = 100, 7

secret = random.randint(1, max_num)
print(f"\nЯ загадал число от 1 до {max_num}. У тебя {lives} жизней!")

while lives > 0:
    guess = int(input(f"\nОсталось жизней: {lives}. Твой вариант: "))

    if guess == secret:
        print(f"Победа! Ты угадал число {secret}!")
        break
    elif guess < secret:
        print("Моё число БОЛЬШЕ.")
    else:
        print("Моё число МЕНЬШЕ.")

    lives -= 1

if lives == 0:
    print(f"\nЖизни закончились! Я загадал число {secret}.")

