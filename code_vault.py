class CodeVault(EscapePuzzle):
    def __init__(self, puzzle_name, answer):
        super().__init__(puzzle_name = "Final Security Lock", answer = 5152)

    def display_puzzle(self):
        print(f"===== FINAL SECURITY LOCK =====")
        print("\nCombine the following clues:")
        print("\n1. Number of letters in the decoded message from Puzzle 1," \
        "\n2. Original security code from Puzzle 2," \
        "\n3. Number of puzzles before this vault.")
        print("\nEnter the final four-digit code.")

    def check_answer(self, user_answer):
        if self.__solved == False:
            if len(str(user_answer)) == 4:
                user_answer = int(user_answer).strip()
                if user_answer == self.__answer:
                    self.mark_solved()
            else:
                self.record_attempt()
                self.is_locked_out()
