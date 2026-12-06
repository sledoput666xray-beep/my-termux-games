import random
import string

print("=== ГЕНЕРАТОР ПАРОЛЕЙ ===")
length = int(input("Введите длину пароля (например, 12): "))

chars = string.ascii_letters + string.digits + "!@#$%^&*"

print("\nВот 5 вариантов на выбор:")
for i in range(1, 6):
    password = "".join(random.choice(chars) for _ in range(length))
    print(f"{i}. {password}")
