from deck import build_standard_deck

def calculate_hand_value(hand: list[dict]) -> int:
    speical_ranks = {
        "J":10,
        "Q":10,
        "K":10,
        "A":1
    }

    for k,v in  hand:
        total = 0
        if v in speical_ranks:
            total += speical_ranks(v)
        else:
                total += int(v)
    return total


def deal_two_each(deck: list[dict], player: dict, dealer: dict) -> None:
    for i in range(2):
        temp1 = deck.pop(0)
        temp2 = deck.pop(0)
        player["hand"].append(temp1)
        dealer["hand"].append(temp2)

    return None


def dealer_play(deck: list[dict], dealer: dict) -> bool:
    return True

def run_full_game(deck: list[dict], player: dict, dealer: dict) -> None:
    pass


# if __name__ == "__main__":
#     deck = build_standard_deck()
#     player = {"hand": [ ] }
#     dealer = {"hand": [ ] }
#     hand1 = player["hand"]
#     hand2 = dealer["hand"]
# deal_two_each(deck,player,dealer)
# print(f"player   {player}")
# print(f"dealer   {dealer}")


