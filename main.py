import random

win = 0
lose = 0

cards = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A']
card_values = {
    '2': 2, '3': 3, '4': 4, '5': 5, '6': 6,
    '7': 7, '8': 8, '9': 9, '10': 10,
    'J': 11, 'Q': 12, 'K': 13, 'A': 14
}
suits = ["❤️", "♦️", "♣️", "♠️"]

while True:
    player_card = random.choice(cards)
    player_suit = random.choice(suits)

    computer_card = random.choice(cards)
    computer_suit = random.choice(suits)
    print("Me",player_card, player_suit)
    print("AI",computer_card, computer_suit)
    if card_values[player_card] > card_values[computer_card]:
        print("Me wins!")
        win += 1
    elif card_values[player_card] < card_values[computer_card]:
        print("AI wins!")
        lose += 1
    else:
        print("Tie!")
    if win == 10:
        print("You won the game!")
        break
    elif lose == 10:
        print("You lost the game!")
        break





