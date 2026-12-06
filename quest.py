import random

hp = 100
damage = 15
inventory = []

def fight(enemy_name, enemy_hp, enemy_dmg):
    global hp
    print(f"\n⚠️ На пути встаёт {enemy_name}! (Здоровье: {enemy_hp})")
    while enemy_hp > 0 and hp > 0:
        print(f"\nТвоё HP: {hp} | HP врага: {enemy_hp}")
        action = input("1 — Ударить | 2 — Использовать аптечку: ")
        if action == "2":
            if "Аптечка" in inventory:
                hp = min(100, hp + 40)
                inventory.remove("Аптечка")
                print(f"Ты применил аптечку! Твоё HP: {hp}")
            else:
                print("В рюкзаке нет аптечек!")
            continue

        hit = random.randint(damage - 3, damage + 5)
        enemy_hp -= hit
        print(f"Ты наносишь {hit} урона!")

        if enemy_hp > 0:
            e_hit = random.randint(enemy_dmg - 2, enemy_dmg + 3)
            hp -= e_hit
            print(f"{enemy_name} атакует в ответ и сносит {e_hit} HP!")

    if hp > 0:
        print(f"✅ {enemy_name} побеждён!")
        return True
    return False

print("=== КВЕСТ: ТАЙНА СТАРОГО БУНКЕРА 2.0 ===")
print("Ты у входа в бункер. Осмотришь окрестности или пойдёшь сразу внутрь?")
if input("1 — Осмотреть кусты | 2 — Сразу войти: ") == "1":
    print("Ты нашёл старый Лом (урон увеличен!) и Аптечку!")
    damage = 28
    inventory.extend(["Лом", "Аптечка"])

visited = set()
while hp > 0:
    print(f"\n--- Главный коридор (HP: {hp} | Инвентарь: {inventory}) ---")
    print("1 — Генераторная | 2 — Оружейная | 3 — Архив | 4 — Идти к лифту (Финал)")
    room = input("Куда пойдёшь? ")

    if room == "1" and "gen" not in visited:
        visited.add("gen")
        if fight("Взбесившийся робот-ремонтник", 45, 12):
            print("На пульте ты находишь Ключ-карту!")
            inventory.append("Ключ-карта")
    elif room == "2" and "arm" not in visited:
        visited.add("arm")
        loot = random.choice(["Бронежилет", "Аптечка", "Лазерный резак"])
        print(f"Ты вскрыл армейский ящик! Внутри: {loot}")
        inventory.append(loot)
        if loot == "Бронежилет":
            hp += 30
            print("Броня добавила +30 к максимальному здоровью!")
        elif loot == "Лазерный резак":
            damage = 40
            print("Теперь твой урон вырос до 40!")
    elif room == "3" and "arc" not in visited:
        visited.add("arc")
        if fight("Мутировавший страж", 65, 16):
            print("В сейфе лежат Секретные документы!")
            inventory.append("Документы")
    elif room == "4":
        break
    else:
        print("Здесь уже пусто или неверный ввод.")

print("\n=== ФИНАЛ ===")
if hp <= 0:
    print("💀 Ты пал в тёмных коридорах бункера...")
elif "Ключ-карта" in inventory and "Документы" in inventory:
    print("🏆 ИДЕАЛЬНАЯ ПОБЕДА: Ты выбрался на лифте с секретными документами!")
elif "Ключ-карта" in inventory:
    print("👍 ХОРОШАЯ КОНЦОВКА: Лифт сработал, ты спасся!")
else:
    print("🚪 ОБЫЧНАЯ КОНЦОВКА: Лифт без карты не поехал, пришлось ползти через вентиляцию.")
