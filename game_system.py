from cipher_puzzle import CipherPuzzle
from logic_puzzle import LogicPuzzle
from code_vault import CodeVault

cipher_terminal = CipherPuzzle()
logic_console = LogicPuzzle()
final_vault = CodeVault()

escape_puzzles = [cipher_terminal, logic_console, final_vault]

def run_puzzle(puzzle):
    puzzle.display_puzzle()
    user_answer = input("Enter your answer: ")

    if puzzle.check_answer(user_answer) == True:
        puzzle.mark_solved = True
        print("\nCongratulations! You've solved the puzzle.")
    else:
        if puzzle.get_attempts == 3:
            print("Security Warning: You have reached the third incorrect attempt.")
        print("\nOops! That's the incorrect answer.")
        print(f"Incorrect Attempts: {puzzle.get_attempts}")
        print(f"Remaining Attempts: {3 - puzzle.get_attempts}")

def get_current_puzzle(puzzle):
    for puzzle in escape_puzzles:
        if puzzle.get_status == False:
            return puzzle
        puzzle.is_locked_out()
    return None

def view_progress(puzzle):
    print("\n===== PUZZLE PROGRESS =====")

    unsolved = False

    for i, puzzle in enumerate(escape_puzzles, start=1):
        if puzzle.mark_solved == True:
            status = "SOLVED"

        elif not unsolved:
            unsolved = True
            if puzzle.get_attempts >= 3:
                status = "SECURITY LOCKED"
            else:
                status = "AVAILABLE"
        
        else:
            status = "LOCKED"
        
        print(f"{i}. {puzzle.puzzle_name} - {status}")

def view_attempts():
    print("===== INCORRECT ATTEMPTS =====")
    for puzzle in escape_puzzles:
        print(f"{puzzle.puzzle_name}: {puzzle.get_attempts}")
    print("\n------------------------------")
    print(f"Total Incorrect Attempts: {sum(puzzle.get_attempts for puzzle in escape_puzzles)}")

def solve_current_puzzle(puzzle):
    if puzzle.is_locked_out == True:
        print("Security Warning: You have reached the third incorrect attempt.")

    else:
        run_puzzle(puzzle)
        if puzzle.mark_solved == True:
            if get_current_puzzle(puzzle) != None:
                print(f"\nThe next puzzle is available:\n{get_current_puzzle(puzzle).puzzle_name}")

    if get_current_puzzle(puzzle) == None:
        print()
        print("=" * 35)
        print("        ESCAPE SUCCESSFUL!\n You have unlocked the laboratory")
        print("=" * 35)
