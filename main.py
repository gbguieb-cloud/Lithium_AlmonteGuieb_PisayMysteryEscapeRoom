from game_system import escape_puzzles, view_progress, view_attempts, solve_current_puzzle

def main():
    puzzle = escape_puzzles[0]
    choice = 0
    while choice != 4:
        print("=" * 35)
        print("     PISAY MYSTERY ESCAPE ROOM")
        print("=" * 35)
        print("1. View Puzzle Progress\n2. Solve Current Puzzle\n3. View Incorrect Attempts\n4. Exit Game")
        choice = int(input("Enter your choice: "))

        if choice == 1:
            view_progress(puzzle)
        elif choice == 2:
            solve_current_puzzle(puzzle)
        elif choice == 3:
            view_attempts(puzzle)
        elif choice == 4:
            print("\nExiting the game. Goodbye!")
            break
        else:
            print("\nInvalid choice. Please try again.")

main()
