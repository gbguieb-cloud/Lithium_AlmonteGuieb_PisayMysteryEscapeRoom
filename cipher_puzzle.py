

class CipherPuzzle(EscapePuzzle):
    def __init__(self):
        super().__init__(puzzle_name, answer)

    def display_puzzle(self):
        print("===== CIPHER TERMINAL =====")
        print("\nDecode the encrypted message:\nQJTBZ")
        print("\nHint: Move each letter one position backward in the alphabet")

        self.puzzle_name = "Cipher Terminal"
        self.__answer = "PISAY"

    def check_answer(self, user_answer):
        if self.__solved == False:
            user_answer = user_answer.strip().upper()
            if user_answer == self.__answer:
                self.mark_solved()
                print("Cipher terminal is solved")
                return True
            else:
                self.record_attempt()
                print("Incorrect attempts increases.")
                self.is_locked_out()
                return False

