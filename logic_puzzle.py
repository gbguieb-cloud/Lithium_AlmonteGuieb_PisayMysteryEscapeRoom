from escape_puzzle import EscapePuzzle

class LogicPuzzle(EscapePuzzle):
    def __init__(self):
        super().__init__(puzzle_name = "Logic Console", answer = 15)

    def display_puzzle(self):
        print("\n===== LOGIC CONSOLE =====")
        print("\nA security code is multiplied by 3,\nthen increased by 12.\nThe result is 57")
        print("\nWhat is the original security code?")

    def check_answer(self, user_answer):
        answer = str(user_answer.strip())
        
        try:
            answer = int(answer)
        except ValueError:
            self.record_attempt()
            return False
        
        if self.is_correct(answer):
            self.mark_solved()
            return True
        else:
            self.record_attempt()
            return False
