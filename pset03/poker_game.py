import cards

while True:
    try:
        p = input("How many players are there? ")
        if p.strip().lower() in ["bye","exit"]:
            break
        p = int(p)
        if p > 10 or p < 2:
            raise ValueError()
        hands = cards.deal(p,5)
        for hand in hands:
            cards_text = " ".join(str(card) for card in hand)
            print(f"{cards_text} is a {cards.poker_classification(hand)}")
    except ValueError:
        print("Must have between 2 and 10 players")

    
    
