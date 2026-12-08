from escape_puzzle import EscapePuzzle

class CodeVault(EscapePuzzle):
    def __init__(self):
        super().__init__(puzzle_name = "Final Security Lock", answer = 5152)

    def display_puzzle(self):
        print(f"\n===== FINAL SECURITY LOCK =====")
        print("\nCombine the following clues:")
        print("\n1. Number of letters in the decoded message from Puzzle 1," \
        "\n2. Original security code from Puzzle 2," \
        "\n3. Number of puzzles before this vault.")
        print("\nEnter the final four-digit code.")

    def check_answer(self, user_answer):
        answer = str(user_answer.strip())
                
        try:
            answer = int(answer)
        except ValueError:
            self.record_attempt()
            return False

        if len(str(user_answer)) == 4:
            if self.is_correct(answer):
                self.mark_solved()
                return True
            else:
                self.record_attempt()
                return False
