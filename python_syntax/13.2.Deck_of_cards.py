from random import shuffle

class Card:
    def __init__(self, value, suit):
        self.value = value
        self.suit = suit
    def __repr__(self):
        return f"{self.value} of {self.suit}"



class Deck:
    def __init__(self):
        suit = ("Hearts", "Diamonds", "Clubs", "Spades")
        value = ("A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K")
        self.cards = [Card(val, s) for s in suit for val in value]
        
    def __repr__(self):
            return f"Deck of {self.count()} cards"  

    def __iter__(self):   #for loop calls __iter__ and it returns an iterator. so next() isn't called
        return iter(self.cards)

    def count(self):
        return len(self.cards)
        
    def _deal(self, num):
        count = self.count()
        actual = min(count, num)
        if not count:
            raise ValueError("All cards have been dealt")
        
        hand = self.cards[-actual:]
        self.cards = self.cards[:-actual]
        return hand

    def deal_card(self):
        return self._deal(1)[0]
    
    def deal_hand(self, hand_size):
        return self._deal(hand_size)
    
    def shuffle(self):
        if self.count() < 52:
            raise ValueError("Only full decks can be shuffled")
        shuffle(self.cards)
        return self 



d = Deck()
# d.cards.pop()
# print(d.count())
# print(d._deal(5))
# print(d._deal(47))
#print(d._deal(5))

d.shuffle()
print(d.cards)
card = d.deal_card()
hand = d.deal_hand(5)
print(card)
print(hand)


print(d)

# making d iterable through __iter__()
for card in d:
    print(card)