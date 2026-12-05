from abc import ABC, abstractmethod

class EscapePuzzle(ABC):
    def __init__(self, puzzle_name):
        self.puzzle_name = ""
        self.__answer = ""
        self.__solved = False
        self.__attempts = 0

    def get_status(self):
        if self.__solved:
            return "Solved"
        elif self.__attempts >= 3:
            return "Locked Out"
        else:
            return "Unsolved"

    def get_attemps(self):
        return self.__attempts

    def is_correct(self, user_answer):
        if user_answer == self.__answer:
            return True

    def mark_solved(self):
        self.__solved = True

    def record_attempt(self):
        self.__attempts += 1

    def is_locked_out(self):
        if self.__attempts >= 3:
            return True

    @abstractmethod
    def display_puzzle(self):
        pass

    @abstractmethod
    def check_answer(self, user_answer):
        pass