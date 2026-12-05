from escape_puzzle import EscapePuzzle

class CipherPuzzle(EscapePuzzle):
    def __init__(self, puzzle_name, answer):
        super().__init__(puzzle_name, answer)
        self.puzzle_name = "Cipher Terminal"
        self.__answer = "PISAY"


    print("===== CIPHER TERMINAL =====")
    print("")
    print("Decode the encrypted message:")
    print("QJTBZ")

    def check_answer(self, user_answer):
        super().is_correct(user_answer)
        
        if self.__answer == "PISAY":
            self.mark_solved()
            return True
        elif self.__answer == "pisay":
            self.mark_solved()
            return True
        elif self.__answer == "Pisay":
            self.mark_solved()
            return True
        elif self.__answer == " pisay":
            self.mark_solved()
            return True
        elif self.__answer == "pisay ":
            self.mark_solved()
            return True
        elif self.__answer == "PISAY ":
            self.mark_solved()
            return True
        elif self.__answer == " PISAY":
            self.mark_solved()
            return True
        else:
            super().record_attempt()
            
            self.mark_solved()
            return False
            