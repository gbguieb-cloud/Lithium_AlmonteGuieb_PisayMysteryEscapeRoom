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

def get_current_puzzle(puzzle):
    allpuzzles = 0
    if puzzle.get_status() == False:
        return puzzle
    for puzzle in escape_puzzles:
        if puzzle.get_status() == True:
            allpuzzles += 1
    if allpuzzles == len(escape_puzzles):
        return None

def view_progress(puzzle):
    if puzzle.mark_solved() == True:
        progress = "SOLVED"

    if puzzle.marked_solved() == False and puzzle.get_attempts() < 3:
        progress = "AVAILABLE"

    if puzzle.get_attempts() == 3:
        progress = "SECURITY LOCKED"

    if puzzle.marked_solved() == False and puzzle.get_attempts() == 0:
        progress = "LOCKED"

    print("===== PUZZLE PROGRESS =====")
    for puzzle in escape_puzzles:
        print(f"{puzzle}. {puzzle.puzzle_name} - {progress}")

def view_attempts():
    print("===== INCORRECT ATTEMPTS =====")
    for puzzle in escape_puzzles:
        print(f"{puzzle.puzzle_name}: {puzzle.get_attempts()}")
    print("------------------------------")
    print(f"\nTotal Incorrect Attempts: {sum(puzzle.get_attempts() for puzzle in escape_puzzles)}")

def solve_current_puzzle(puzzle):
    get_current_puzzle(puzzle)
    if get_current_puzzle(puzzle) == None:
        print("=" * 35)
        print("        ESCAPE SUCCESSFUL!\n You have unlocked the laboratory")
        print("=" * 35)
    
    elif puzzle.is_locked_out() == True:
        print("Security Warning: You have reached the third incorrect attempt.")

    else:
        run_puzzle(puzzle)
        if puzzle.is_correct() == True:
            if get_current_puzzle(puzzle) != None:
                print(f"\nThe next puzzle is available:\n{get_current_puzzle(puzzle).puzzle_name}")
        else:
            print("menu")
