import random
from card import Card

class Deck:
    def __init__(self, cards=None, mode="empty"):
        """
        Initialize the Deck.

        Args:
            cards (list, optional): A list of Card instances to initialize the deck with.
                If a string is passed (e.g., 'full', 'no_jokers', 'empty'), it will be treated as the mode parameter.
            mode (str, optional): The initialization mode, used if cards is None.
                Can be:
                - 'empty' (default): Starts with an empty deck.
                - 'full': Starts with a full deck of 54 cards (52 standard cards + 2 jokers).
                - 'no_jokers': Starts with 52 standard cards (excluding jokers).
        """
        if isinstance(cards, str):
            mode = cards
            cards = None

        if cards is not None:
            self._cards = list(cards)
        else:
            self._cards = []
            mode_lower = mode.lower()
            if mode_lower == "full":
                # Create standard 52 cards
                for suit in range(4):
                    for value in range(1, 14):
                        self._cards.append(Card(value, suit))
                # Add 2 Jokers: 1 black (suit 0), 1 red (suit 1)
                self._cards.append(Card(0, 0))
                self._cards.append(Card(0, 1))
            elif mode_lower in ("no_jokers", "full_no_jokers"):
                # Create standard 52 cards without jokers
                for suit in range(4):
                    for value in range(1, 14):
                        self._cards.append(Card(value, suit))
            elif mode_lower == "empty":
                pass
            else:
                raise ValueError(
                    f"Unknown initialization mode '{mode}'. "
                    f"Expected 'empty', 'full', or 'no_jokers'."
                )

    def get(self, index):
        """
        Get the Card at the specified index.

        Args:
            index (int): The index of the card to retrieve.

        Returns:
            Card: The card at the specified index.
        """
        return self._cards[index]

    def add(self, card):
        """
        Add a Card to the end of the deck.

        Args:
            card (Card): The Card instance to add.
        """
        if not isinstance(card, Card):
            raise TypeError("Only Card instances can be added to the Deck.")
        self._cards.append(card)

    def remove(self, card):
        """
        Remove a card from the deck.
        Can accept either a Card instance or a tuple/list of (value, suit).
        Removes the first occurrence that matches.

        Args:
            card (Card or tuple): The Card instance or (value, suit) to remove.

        Returns:
            Card: The removed card.
        """
        if isinstance(card, Card):
            target_value, target_suit = card.value, card.suit
        elif isinstance(card, (list, tuple)) and len(card) == 2:
            target_value, target_suit = card[0], card[1]
        else:
            raise TypeError("Argument must be a Card instance or a (value, suit) tuple/list.")

        for i, c in enumerate(self._cards):
            if c.value == target_value and c.suit == target_suit:
                return self._cards.pop(i)
        
        raise ValueError(f"Card with value={target_value} and suit={target_suit} not found in the deck.")

    def remove_at(self, index):
        """
        Remove and return the Card at the specified index.

        Args:
            index (int): The index of the card to remove.

        Returns:
            Card: The removed card.
        """
        return self._cards.pop(index)

    def shuffle(self):
        """
        Randomly shuffle the deck in place.
        """
        random.shuffle(self._cards)

    def __len__(self):
        """
        Return the number of cards in the deck.
        """
        return len(self._cards)

    def __getitem__(self, index):
        """
        Allow index access and slicing of the deck (e.g. deck[0], deck[1:5]).
        """
        if isinstance(index, slice):
            return Deck(cards=self._cards[index])
        return self._cards[index]

    def __setitem__(self, index, card):
        """
        Allow setting a card at a specific index.
        """
        if not isinstance(card, Card):
            raise TypeError("Only Card instances can be assigned to the Deck.")
        self._cards[index] = card

    def __iter__(self):
        """
        Allow iterating through the deck.
        """
        return iter(self._cards)

    def __repr__(self):
        """
        Return a string representation of the Deck.
        """
        return f"Deck(cards={len(self._cards)})"