from abc import ABC, abstractmethod

class EscapePuzzle(ABC):
    def __init__(self, puzzle_name, answer):
        self.puzzle_name = puzzle_name
        self.__answer = answer
        self.__solved = False
        self.__attempts = 0

    def get_status(self):
        return self.__solved

    def get_attempts(self):
        return self.__attempts

    def is_correct(self, answer):
        return answer.strip().upper() == self.__answer.strip().upper()

    def mark_solved(self):
        self.__solved = True
        return

    def record_attempt(self):
        incorrect_attempts += 1
        return incorrect_attempts

    def is_locked_out(self):
        if self.__solved == False:
            if incorrect_attempts == 3:
                print("YOU ARE LOCKED OUT")
                return True
        return False

    @abstractmethod
    def display_puzzle(self):
        pass
    @abstractmethod
    def check_answer(user_answer):
        pass
    
