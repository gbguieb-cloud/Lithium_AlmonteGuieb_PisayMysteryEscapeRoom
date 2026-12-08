from abc import ABC, abstractmethod

class EscapePuzzle(ABC):
    @abstractmethod
    def __init__(self, puzzle_name, answer):
        self.puzzle_name = puzzle_name
        self.__answer = answer
        self.__solved = False
        self.__attempts = 0

    @property
    def get_status(self):
        return self.__solved

    @property
    def get_attempts(self):
        return self.__attempts

     def is_correct(self, user_answer):
        return user_answer.strip().upper() == self.__answer.strip().upper()

    def mark_solved(self):
        self.__solved = True
        return self.__solved

    def record_attempt(self):
        self.__attempts += 1
        return self.__attempts

    def is_locked_out(self):
        if self.__solved == False:
            if self.__attempts >= 3:
                print("==YOU ARE LOCKED OUT===")
                return True
        return False

    @abstractmethod
    def display_puzzle(self):
        pass

    @abstractmethod
    def check_answer(self, user_answer):
        pass
