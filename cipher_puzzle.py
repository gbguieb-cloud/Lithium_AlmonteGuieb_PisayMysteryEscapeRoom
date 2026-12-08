from escape_puzzle import EscapePuzzle

class CipherPuzzle(EscapePuzzle):
    def __init__(self):
        super().__init__(puzzle_name = "Cipher Terminal", answer = "PISAY")

    def display_puzzle(self):
        print("\n===== CIPHER TERMINAL =====")
        print("\nDecode the encrypted message:\nQJTBZ")
        print("\nHint: Move each letter one position backward in the alphabet")

    def check_answer(self, user_answer):        
        if self.get_status:
            return True
        if self.is_locked_out():
            return False
        
        answer = user_answer.strip().upper()

        if self.is_correct(answer):
            self.mark_solved()
            return True
        else:
            self.record_attempt()
            return False
