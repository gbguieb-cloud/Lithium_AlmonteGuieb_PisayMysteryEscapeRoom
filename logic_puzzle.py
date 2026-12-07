class LogicPuzzle(EscapePuzzle):
    def __init__(self):
        super().__init__(puzzle_name, answer)
        self.puzzle_name = "Logic Console"
        self.__answer = 15
class LogicPuzzle(EscapePuzzle):
    def __init__(self):
        super().__init__(puzzle_name = "Logic Console", answer = 15)

    def display_puzzle(self):
        print("=====LOGIC CONSOLE=====")
        print("A security code is multiplied by 3")
        print("Then increased by 12")
        print("The result is 57")
        print("What is the original security code?")
    def display_puzzle(self):
        print("===== LOGIC CONSOLE =====")
        print("\nA security code is multiplied by 3,\nthen increased by 12.\nThe resuly is 57")
        print("\nWhat is the original security code?")

    def check_answer(user_answer):
        while True:
            try:
                number = int(input("Enter a whole number: "))
                break 
            except ValueError:
                print("Invalid input. Please enter digits only.")
        
                if number != 15:
                    incorrect_attempts += 1
                else:
                    return True


    def check_answer(self, user_answer):
        if self.__solved == False:
            try:
                user_answer = int(user_answer.strip())
                if user_answer == self.__answer:
                    self.mark_solved()
                else:
                    self.record_attempt()
                    self.is_locked_out()
            except ValueError:
                print("Invalid input.")

