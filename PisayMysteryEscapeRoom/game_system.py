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
    puzzle.check_answer(user_answer)

