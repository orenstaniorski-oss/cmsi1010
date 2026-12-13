from dataclasses import dataclass
from random import shuffle
from collections import Counter


@dataclass(frozen=True)
class Card:
    suit: str
    rank: int

    def __post_init__(self):
        if self.suit not in ("S", "H", "D", "C"):
            raise ValueError("suit must be one of 'S', 'H', 'D', 'C'")
        if self.rank not in range(1, 14):
            raise ValueError("rank must be an integer between 1 and 13")

    def __str__(self):
        suit_str = {"S": "♠", "H": "♥", "D": "♦", "C": "♣"}[self.suit]
        rank_str = {1: "A", 11: "J", 12: "Q", 13: "K"}.get(
            self.rank, str(self.rank))
        return f"{rank_str}{suit_str}"


def standard_deck():
    return [Card(suit, rank) for suit in "SHDC" for rank in range(1, 14)]


def shuffled_deck():
    cards = standard_deck()
    shuffle(cards)
    return cards


def deal_one_five_card_hand():
    deck = shuffled_deck()
    return set(deck[:5])


def deal(number_of_hands, cards_per_hand):
    if not isinstance(number_of_hands, int) or not isinstance(cards_per_hand, int):
        raise TypeError("Must input two integers")
    elif number_of_hands <= 0:
        raise ValueError("Need at least 1 hand")
    elif cards_per_hand <= 0:
        raise ValueError("Need at least 1 card")
    elif (number_of_hands * cards_per_hand) > 52:
        raise ValueError("Not enough cards in deck")
    hands = []
    deck = shuffled_deck()
    for hand in range(0,number_of_hands):
        new_hand = set(deck[:cards_per_hand])
        deck = deck[cards_per_hand:]
        hands.append(new_hand)
    return hands

    # Return a list of sets, each containing the cards for one hand.
    # You must validate the input parameters according to the test
    # cases that you will find in cards_test.py. Make sure to remove
    # this comment and the pass statement below before submitting.




    # Returns a string describing the poker hand. First, validate the input
    # to make sure it is a set of 5 cards, and raise the appropriate error
    # (TypeError or ValueError) if necessary.
    #
    # Then return one of the following strings:
    # "High Card", "One Pair", "Two Pair", "Three of a Kind",
    # "Straight", "Flush", "Full House", "Four of a Kind",
    # "Straight Flush", "Royal Flush"
    #
    # Make sure to remove this comment and the pass statement below
    # before submitting.


def poker_classification(hand):
    if not isinstance(hand, set):
        raise TypeError("Input must be a set")
    elif len(hand) != 5:
        raise ValueError("Hand must have exactly 5 cards")
    
    ranks = sorted([card.rank for card in hand])
    rank_counts = sorted(list((Counter(card.rank for card in hand)).values()), reverse=True)
    suits = [card.suit for card in hand]
    
    flush = (len(set(suits)) == 1)
    straight = (all(ranks[n] == ranks[n-1] + 1 for n in range(1, len(ranks))) or (ranks == [1,10,11,12,13]))
    four_of_a_kind = (rank_counts == [4,1])
    full_house = (rank_counts == [3,2])
    three_of_a_kind = (rank_counts == [3,1,1])
    two_pairs = (rank_counts == [2,2,1])
    one_pair = (rank_counts == [2,1,1,1])

    if flush and ranks == [1,10,11,12,13]:
        return "Royal Flush"
    elif flush and straight:
        return "Straight Flush"
    elif flush:
        return "Flush"
    elif four_of_a_kind:
        return "Four of a Kind"
    elif full_house:
        return "Full House"
    elif straight:
        return "Straight"
    elif three_of_a_kind:
        return "Three of a Kind"
    elif two_pairs:
        return "Two Pair"
    elif one_pair:
        return "One Pair"
    else:
        return "High Card"

