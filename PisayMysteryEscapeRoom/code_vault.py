from escape_puzzle import EscapePuzzle

class CodeVault(EscapePuzzle):
    def __init__(self):
        super().__init__("Final Security Lock", "5152")

    def display_puzzle(self):
        print("===== FINAL SECURITY LOCK =====")
        print("Combine the following clues:")
        print("1. Number of letters in the decoded")
        print("   message from Puzzle 1.")
        print("2. Original security code from Puzzle 2.")
        print("3. Number of puzzles before this vault.")
        print("Enter the final four-digit code.")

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