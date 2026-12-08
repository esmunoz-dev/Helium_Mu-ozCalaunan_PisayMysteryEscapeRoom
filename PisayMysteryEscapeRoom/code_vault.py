from escape_puzzle import EscapePuzzle

class Code_Vault(EscapePuzzle):
    def __init__(self, puzzle_name, answer):
        super().__init__(puzzle_name, answer)
        self.puzzle_name = "Final Security Lock" 
        self.answer = "5152"


    print("===== FINAL SECURITY LOCK =====")
    print("")
    print("Combine the following clues:")
    print("")
    print("1. Number of letters in the decoded message from Puzzle 1.")
    print("")
    print("2. Original security code from Puzzle 2.")
    print("")
    print("3. Number of puzzles before this vault.")
    print("")
    print("Enter the final 4-digit code.")

    def check_answer(self, user_answer):
        super().is_correct(user_answer)

        self.__answer == self.__answer.strip()
        if len(self.__answer) != 4:
               super().record_attempt()

        if self.__answer == "5152":
                        self.mark_solved()
        elif self.__answer == 5152:
                        self.mark_solved()
        else:
                    super().record_attempt()
                    
                    self.mark_solved()
                    return False