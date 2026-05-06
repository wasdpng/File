import tkinter as tk
import random

class BlackjackGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Python Blackjack")
        self.root.geometry("400x600") # Increased height slightly for more text

        self.deck = []
        self.player_hand = []
        self.dealer_hand = []
        self.status_label = tk.Label(root, text="Press 'New Game' to start.", font=("Arial", 12, "bold"))
        self.status_label.pack(pady=10)
        self.dealer_label = tk.Label(root, text="Dealer: ", font=("Arial", 10))
        self.dealer_label.pack()
        self.player_label = tk.Label(root, text="Player: ", font=("Arial", 10))
        self.player_label.pack(pady=10)
        self.btn_frame = tk.Frame(root)
        self.btn_frame.pack(pady=10)
        self.hit_btn = tk.Button(self.btn_frame, text="Hit", command=self.hit, state=tk.DISABLED, width=10)
        self.hit_btn.grid(row=0, column=0, padx=5)
        self.stand_btn = tk.Button(self.btn_frame, text="Stand", command=self.stand, state=tk.DISABLED, width=10)
        self.stand_btn.grid(row=0, column=1, padx=5)
        self.new_game_btn = tk.Button(root, text="New Game", command=self.new_game, width=20)
        self.new_game_btn.pack(pady=10)

        info_text = (
            "How it works:\n\n"
            "1. Goal: Get as close to 21 as possible without going over.\n"
            "2. Face cards (J, Q, K) are worth 10.\n"
            "3. Ace is worth 11 unless that total puts you \n"
            "   over 21, in which case it is worth 1.\n"
            "4. Dealer must hit until they have at least 17."
        )
        self.info_label = tk.Label(root, text=info_text, font=("Arial", 9), justify="left", bg="#f0f0f0", padx=10, pady=10)
        self.info_label.pack(fill="x", pady=20)

    def create_deck(self):
        suits = ['♠', '♥', '♦', '♣']
        ranks = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A']
        self.deck = [f"{rank}{suit}" for suit in suits for rank in ranks]
        random.shuffle(self.deck)

    def get_value(self, card):
        rank = card[:-1]
        if rank in ['J', 'Q', 'K']: return 10
        if rank == 'A': return 11
        return int(rank)

    def calculate_score(self, hand):
        score = sum(self.get_value(card) for card in hand)
        # Count how many Aces are in the hand
        aces = sum(1 for card in hand if card[:-1] == 'A')
        
        while score > 21 and aces:
            score -= 10
            aces -= 1
        return score

    def update_ui(self, reveal_dealer=False):
        d_hand = self.dealer_hand if reveal_dealer else [self.dealer_hand[0], "??"]
        d_score = self.calculate_score(self.dealer_hand) if reveal_dealer else "?"
        
        self.dealer_label.config(text=f"Dealer: {' '.join(d_hand)} (Score: {d_score})")
        self.player_label.config(text=f"Player: {' '.join(self.player_hand)} (Score: {self.calculate_score(self.player_hand)})")

    def new_game(self):
        self.create_deck()
        self.player_hand = [self.deck.pop(), self.deck.pop()]
        self.dealer_hand = [self.deck.pop(), self.deck.pop()]
        self.hit_btn.config(state=tk.NORMAL)
        self.stand_btn.config(state=tk.NORMAL)
        self.new_game_btn.config(state=tk.DISABLED)
        self.status_label.config(text="Your turn!")
        self.update_ui()

    def hit(self):
        self.player_hand.append(self.deck.pop())
        self.update_ui()
        if self.calculate_score(self.player_hand) > 21:
            self.status_label.config(text="Busted! You lose.")
            self.end_game()

    def stand(self):
        while self.calculate_score(self.dealer_hand) < 17:
            self.dealer_hand.append(self.deck.pop())
        
        self.update_ui(reveal_dealer=True)
        player_score = self.calculate_score(self.player_hand)
        dealer_score = self.calculate_score(self.dealer_hand)

        if dealer_score > 21 or player_score > dealer_score:
            self.status_label.config(text="You Win!")
        elif player_score < dealer_score:
            self.status_label.config(text="Dealer Wins.")
        else:
            self.status_label.config(text="Push (Tie).")
        self.end_game()

    def end_game(self):
        self.hit_btn.config(state=tk.DISABLED)
        self.stand_btn.config(state=tk.DISABLED)
        self.new_game_btn.config(state=tk.NORMAL)

if __name__ == "__main__":
    root = tk.Tk()
    game = BlackjackGame(root)
    root.mainloop()