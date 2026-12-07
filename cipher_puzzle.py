class CipherPuzzle(EscapePuzzle):
    def __init__(self):
        super().__init__(puzzle_name = "Cipher Terminal", answer = "PISAY")

class CipherPuzzle(EscapePuzzle):
    def __init__(self):
    def display_puzzle(self):
        print("===== CIPHER TERMINAL =====")
        print("\nDecode the encrypted message:\nQJTBZ")
        print("\nHint: Move each letter one position backward in the alphabet")

        super().__init__(puzzle_name, answer)
        self.puzzle_name = "Cipher Terminal
        self.__answer = "PISAY"

        def display_puzzle(self):
            print("=====CIPHER TERMINAL=====")\
            print("Decode the encrypted message":)
            print("QJTBZ")
            print("Hint: Move each letter one position backward in the alphabet. ;>")

        def check_answer(user_answer):
            if user_answer.upper() = "PISAY":
                print("Cipher Terminal is: Solved!")
                return True
            else:
                incorrect_attempts=+1
                print("Incorrect attempts ioncreases")
                return False

        

    def check_answer(self, user_answer):
        if self.__solved == False:
            user_answer = user_answer.strip().upper()
            if user_answer == self.__answer:
                self.mark_solved()
            else:
                self.record_attempt()
                self.is_locked_out()

