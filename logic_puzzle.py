#==========================LOGIC TERMINAL===============================================
class LogicPuzzle(EscapePuzzle):
    def __init__(self):
        super().__init__("Logic Console", 15)

    def display_puzzle(self):
        print("\n===== LOGIC CONSOLE =====")
        print("\nA security code is multiplied by 3,\nthen increased by 12.\nThe result is 57")
        print("\nWhat is the original security code?")

    def check_answer(self, user_answer):
        if self._EscapePuzzle__solved == False:
            try:
                user_answer = int(user_answer.strip())
                if user_answer == int(self._EscapePuzzle__answer):
                    self.mark_solved()
                    print("Logic Console is solved")
                    return True
                else:
                    self.record_attempt()
                    attempts = self.record_attempt()
                    print(f"Incorrect attempts increases. Your current attempts: {attempts}")
                    self.is_locked_out()
                    return False
            except ValueError:
                print("Invalid input.Please input letters")

my_puzzle = LogicPuzzle()
my_puzzle.display_puzzle()
user_answer = input("Enter your answer: ")
my_puzzle.check_answer(user_answer)


