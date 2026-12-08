from cipher_puzzle import CipherPuzzle
from logic_puzzle import LogicPuzzle
from code_vault import Code_Vault


cipher_terminal = CipherPuzzle()
logic_console = LogicPuzzle()
final_vault = Code_Vault()

escape_puzzles = [cipher_terminal, logic_console, final_vault]

def run_puzzle(puzzle):
    puzzle.display_puzzle()
    user_answer = input("yo whats yo answer")
    yeah = puzzle.check_answer(user_answer)
    
    if yeah is True:
        print("Correct answer, now what?")
        print("Current attempts: ", (puzzle.__attempts))
        attempts_left = puzzle.__attempts - 3
        print("Attempts left: ", (attempts_left))

    if yeah is False:
        print("Wrong answer, read carefully, and recall what was given")
        print("Current attempts: ", (puzzle.__attempts))
        attempts_left = puzzle.__attempts - 3
        print("Attempts left: ", (attempts_left))
        if puzzle.__attempts >= 3:
            print("locked out?")
