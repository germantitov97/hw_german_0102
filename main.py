import random

win = 0
lose = 0


for _ in range(10):
    player_card = random.choice([2, 3, 4, 5, 6, 7, 8, 9, 10, 'J', 'Q', 'K', 'A'])
    player_suit = random.choice(["❤️", "♦️", "♣️", "♠️"])
    computer_card = random.choice([2, 3, 4, 5, 6, 7, 8, 9, 10, 'J', 'Q', 'K', 'A'])
    computer_suit = random.choice(["❤️", "♦️", "♣️", "♠️"])
    print("Me",player_card, player_suit)
    print("AI",computer_card, computer_suit)
    if player_card > computer_card:
        print("Me wins!")
        win += 1
    elif player_card < computer_card:
        print("AI wins!")
        lose += 1
    elif player_card == computer_card:
        print("Tie!")



