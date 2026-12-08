from escape_puzzle import EscapePuzzle

#=========================CIPHER TERMINAL====================================
class CipherPuzzle(EscapePuzzle):
    def __init__(self):
        super().__init__("Cipher Terminal", "PISAY")

    def display_puzzle(self):
        print("===== CIPHER TERMINAL =====")
        print("\nDecode the encrypted message:\n  \nQJTBZ")
        print("\nHint: Move each letter one position backward in the alphabet")

    def check_answer(self, user_answer):
        if self._EscapePuzzle__solved == False:
            user_answer = user_answer.strip().upper()
            if user_answer == self._EscapePuzzle__answer:
                self.mark_solved()
                print("Cipher terminal is solved")
                return True
            else:
                self.record_attempt()
                attempts = self.record_attempt()
                print(f"Incorrect attempts increases. Your current attempts: {attempts}")
                self.is_locked_out()
                return False

my_puzzle = CipherPuzzle()
my_puzzle.display_puzzle()
user_answer = input("Enter your answer: ")
my_puzzle.check_answer(user_answer)


