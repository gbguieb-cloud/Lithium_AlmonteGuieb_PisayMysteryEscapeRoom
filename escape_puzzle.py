import abstractmethod from abc

class EscapePuzzle:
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

    @property
    def is_correct(self, user_answer):
        print(f"Your answer: {user_answer}")
        print(f"Correct answer: {self.__answer}")

    @solved.setter
    def mark_solved(self):
        self.__solved = True

    @attempts.setter
    def record_attempt(self):
        if self.__attempts <= 3:
            self.__attempts += 1


    def is_locked_out(self):
        if self.__attempts == 3:
            return True

    @abstractmethod
    def display_puzzle(self):
        pass

    @abstractmethod
    def check_answer(self, user_answer):
        pass
