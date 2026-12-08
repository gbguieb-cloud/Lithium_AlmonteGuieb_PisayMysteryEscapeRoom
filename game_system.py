from PisayMysteryEscapeRoom.cipher_puzzle import CipherPuzzle
from PisayMysteryEscapeRoom.logic_puzzle import LogicPuzzle
from PisayMysteryEscapeRoom.code_vault import CodeVault

cipher_terminal = CipherPuzzle()
logic_console = LogicPuzzle()
final_vault = CodeVault()

escape_puzzles = [cipher_terminal, logic_console, final_vault]

def run_puzzle(puzzle):
    if puzzle.attempts == 3:
        print("Security Warning: You have reached the third incorrect attempt.")
    puzzle.display_puzzle()
    user_answer = input("Enter your answer: ")
    puzzle.check_answer(user_answer)

    if puzzle.mark_solved() == True and puzzle.attempts <= 3:
        print("Congratulations! You've solved the puzzle.")
    else:
        print("Incorrect answer.")
        print(f"Incorrect Attempts: {puzzle.attempts}")
        print(f"Remaining Attempts: {3 - puzzle.attempts}")

    return puzzle.check_answer(user_answer)
