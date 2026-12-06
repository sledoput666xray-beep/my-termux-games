import random

ranks = {
    "2": 2, "3": 3, "4": 4, "5": 5, "6": 6, "7": 7, "8": 8, "9": 9, "10": 10,
    "Валет": 10, "Дама": 10, "Король": 10, "Туз": 11
}
suits = ["♠", "♥", "♦", "♣"]

def draw_card():
    return (random.choice(list(ranks.keys())), random.choice(suits))

def calc_score(hand):
    score = sum(ranks[card[0]] for card in hand)
    aces = sum(1 for card in hand if card[0] == "Туз")
    while score > 21 and aces > 0:
        score -= 10
        aces -= 1
    return score

def show_hand(hand):
    return ", ".join(f"{r} {s}" for r, s in hand)

balance = 1000
print("=== Игра «Очко» (21) ===")

while balance > 0:
    print(f"\nТвой баланс: {balance} монет")
    bet = int(input("Сделай ставку (0 — выход): "))

    if bet == 0:
        break
    if bet < 0 or bet > balance:
        print("Неверная ставка!")
        continue

    player = [draw_card(), draw_card()]
    dealer = [draw_card(), draw_card()]

    print(f"\nТвои карты: {show_hand(player)} (очков: {calc_score(player)})")
    print(f"Первая карта дилера: {dealer[0][0]} {dealer[0][1]}")

    while calc_score(player) < 21:
        choice = input("1 — Взять карту | 2 — Хватит: ")
        if choice == "1":
            card = draw_card()
            player.append(card)
            print(f"Выпало: {card[0]} {card[1]}. Твои карты: {show_hand(player)} (очков: {calc_score(player)})")
        elif choice == "2":
            break

    p_score = calc_score(player)
    if p_score > 21:
        print(f"Перебор! Ты потерял {bet} монет.")
        balance -= bet
    else:
        print(f"\nКарты дилера: {show_hand(dealer)} (очков: {calc_score(dealer)})")
        while calc_score(dealer) < 17:
            card = draw_card()
            dealer.append(card)
            print(f"Дилер берёт: {card[0]} {card[1]} (очков: {calc_score(dealer)})")

        d_score = calc_score(dealer)
        if d_score > 21 or p_score > d_score:
            print(f"Победа! Ты выиграл +{bet} монет!")
            balance += bet
        elif p_score < d_score:
            print(f"Поражение! Ты потерял {bet} монет.")
            balance -= bet
        else:
            print("Ничья! Ставка остаётся при тебе.")

if balance == 0:
    print("\nМонеты закончились! Игра окончена.")
else:
    print(f"\nТы забрал {balance} монет. До встречи!")
