from escape_puzzle import EscapePuzzle

class LogicPuzzle(EscapePuzzle):
    def __init__(self, puzzle_name, answer):
        super().__init__(puzzle_name, answer)
        self.puzzle_name = "Logic Console"
        self.__answer = "15"

    print("===== LOGIC CONSOLE =====")
    print("")
    print("A security code is multiplied by 3,")
    print("then increased by 12.")
    print("The result is 57.")

    def check_answer(self, user_answer):
        super().is_correct(user_answer)
        try:

            if self.__answer == "15":
                self.mark_solved()
                return True
            elif self.__answer == " 15":
                self.mark_solved()
                return True
            elif self.__answer == " 15":
                self.mark_solved()
                return True
            elif self.__answer == "15 ":
                self.mark_solved()
                return True
            elif self.__answer == 15:
                self.mark_solved()
                return True
        except (ValueError, TypeError):
            super().record_attempt()
            
            self.mark_solved()
            return False

