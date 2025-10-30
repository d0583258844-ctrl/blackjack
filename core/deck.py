import random
def build_standard_deck() -> list[dict]:
    my_deck = []
    temp_cards = {}
    CARDS_RANKS = ["2", "3", "4", "5", "6", "7", "8", "9" ,"10" ,"J", "Q", "K", "A" ]
    CARDS_SUITES = ["h", "s", "d", "c"]
    
    for suit in CARDS_SUITES:
        
        for rank in CARDS_RANKS:
            temp_cards = {}
            temp_cards["suit"] = suit
            temp_cards["rank"] = rank
            my_deck.append(temp_cards)
    return my_deck


deck = build_standard_deck()
def shuffle_by_suit(deck: list[dict], swaps: int = 5000) -> list[dict]:
    index1 = random.randint(0, 51)
    index2 = random.randint(0, 51)
    for _ in range(5000):
        if index1 == index2:
            continue
        else:
            deck[index1],deck[index2] =  deck[index2],deck[index1]
    return deck

