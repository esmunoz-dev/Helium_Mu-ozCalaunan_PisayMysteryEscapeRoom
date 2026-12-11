from cipher_puzzle import CipherPuzzle
from logic_puzzle import LogicPuzzle
from code_vault import CodeVault

cipher_terminal = CipherPuzzle()
logic_console = LogicPuzzle()
final_vault = CodeVault()

escape_puzzles = [cipher_terminal, logic_console, final_vault]

def run_puzzle(puzzle):
    puzzle.display_puzzle()
    user_answer = input("Enter your answer: ")
    is_solved = puzzle.check_answer(user_answer)
    
    attempts = puzzle.get_attempts()
    attempts_left = 3 - attempts

    if is_solved:
        print("Correct! Puzzle unlocked.")
        print("Incorrect attempts:", attempts)
        print("Attempts remaining:", attempts_left)
    else:
        print("Incorrect answer.")
        print("Incorrect attempts:", attempts)
        print("Attempts remaining:", attempts_left)
        if puzzle.is_locked_out():
            print("SECURITY WARNING: Maximum attempts reached! This puzzle is now SECURITY LOCKED.")

    return is_solved

def get_current_puzzle():
    for puzzle in escape_puzzles:
        if not puzzle.get_status():
            return puzzle
    return None

def view_progress():
    print("===== PUZZLE PROGRESS =====")
    found_unsolved = False

    for index, puzzle in enumerate(escape_puzzles, start=1):
        if puzzle.get_status():
            status = "SOLVED"
        elif not found_unsolved:
            found_unsolved = True
            if puzzle.is_locked_out():
                status = "SECURITY LOCKED"
            else:
                status = "AVAILABLE"
        else:
            status = "LOCKED"

        print(f"{index}. {puzzle.puzzle_name} - {status}")

def view_attempts():
    print("===== INCORRECT ATTEMPTS =====")
    total_attempts = 0

    for puzzle in escape_puzzles:
        attempts = puzzle.get_attempts()
        total_attempts += attempts
        print(f"{puzzle.puzzle_name}: {attempts}")

    print("----------------------------")
    print(f"Total Incorrect Attempts: {total_attempts}")

def display_escape_success():
    print("====================================")
    print("         ESCAPE SUCCESSFUL!")
    print("You have unlocked the laboratory!")
    print("====================================")

def solve_current_puzzle():
    current_puzzle = get_current_puzzle()

    if current_puzzle is None:
        display_escape_success()
        return

    if current_puzzle.is_locked_out():
        print(f"SECURITY WARNING: {current_puzzle.puzzle_name} is SECURITY LOCKED! You cannot attempt this puzzle again.")
        return

    solved = run_puzzle(current_puzzle)

    if solved:
        next_puzzle = get_current_puzzle()
        if next_puzzle is not None:
            print(f"{next_puzzle.puzzle_name} is now AVAILABLE!")
        else:
            display_escape_success()
    else:
        print("Returning to the main menu...")