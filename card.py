class Card:
    """
    Represents a standard playing card or a Joker[cite: 1].
    """
    def __init__(self, value, suit):
        """
        Initializes a new Card instance[cite: 1].

        Args:
            value (int): The numerical value of the card (0 for Joker, 1-13 for standard cards)[cite: 1].
            suit (int): The numerical representation of the suit (0: Spades, 1: Hearts, 2: Diamonds, 3: Clubs)[cite: 1].
        """
        self.value = value  #[cite: 1]
        self.suit = suit  #[cite: 1]

    def get_value(self):
        """
        Retrieves the numerical value of the card[cite: 1].

        Returns:
            int: The card's numerical value[cite: 1].
        """
        return self.value  #[cite: 1]

    def get_value_name(self):
        """
        Retrieves the string representation of the card's value, translating face cards and Jokers into their respective names[cite: 1].

        Returns:
            str: The name of the face card ('Joker', 'Jack', 'Queen', 'King') or the string form of the numerical value[cite: 1].
        """
        special_names = {
            0: "Joker",
            11: "Jack",
            12: "Queen",
            13: "King"
        }  #[cite: 1]

        if self.value in special_names:  #[cite: 1]
            return special_names[self.value]  #[cite: 1]
        else:
            return str(self.value)  #[cite: 1]

    def get_suit(self):
        """
        Retrieves the numerical index representing the suit of the card[cite: 1].

        Returns:
            int: The card's numerical suit[cite: 1].
        """
        return self.suit  #[cite: 1]

    def get_suit_name(self):
        """
        Retrieves the standard name of the card's suit based on its integer representation[cite: 1].

        Returns:
            str or None: The standard name of the suit, or None if the card is a Joker[cite: 1].
        """
        if self.value == 0:  #[cite: 1]
            return None  #[cite: 1]
        else:
            suit_names = ["Spades", "Hearts", "Diamonds", "Clubs"]  #[cite: 1]
            return suit_names[self.suit]  #[cite: 1]

    def get_color_name(self):
        """
        Retrieves the color of the card based on its designated suit[cite: 1].

        Returns:
            str: 'black' for Spades and Clubs, 'red' for Hearts and Diamonds[cite: 1].
        """
        if self.suit % 3 == 0:  #[cite: 1]
            return "black"  #[cite: 1]
        else:
            return "red"  #[cite: 1]

    def get_unicode_representation(self):
        """
        Retrieves the standard Unicode character representing the playing card.

        Returns:
            str: The Unicode character corresponding to the card's value and suit.
        """
        if self.value == 0:
            return chr(0x1F0CF)  # Unicode for Playing Card Black Joker

        # Base Unicode hex values for suits: Spades (0x1F0A0), Hearts (0x1F0B0), Diamonds (0x1F0C0), Clubs (0x1F0D0)
        suit_base = 0x1F0A0 + (self.suit * 0x10)

        # Calculate the offset for the card value.
        # Unicode implements a 'Knight' playing card at offset 12 (0xC),
        # which shifts the Queen to 13 (0xD) and the King to 14 (0xE).
        value_offset = self.value
        if self.value >= 12:
            value_offset += 1

        return chr(suit_base + value_offset)