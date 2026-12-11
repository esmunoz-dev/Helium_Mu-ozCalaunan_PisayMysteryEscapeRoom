#Pisay Mystery Escape Room
#CS 3 - OOP
#Summative Assessment 2.3
#9 - Helium

#Text Based Python puzzle game
#1. **Cipher Terminal (`CipherPuzzle`)** – Decode a encrypted message.
#2. **Logic Console (`LogicPuzzle`)** – Solve an algebraic security code puzzle with numeric input validation.
#3. **Final Security Lock (`CodeVault`)** – Combine clues from the previous challenges into a four-digit passkey.

PisayMysteryEscapeRoom/
escape_puzzle.py   # Abstract base class (EscapePuzzle)
cipher_puzzle.py   # Subclass for Puzzle 1 (Cipher Terminal)
logic_puzzle.py    # Subclass for Puzzle 2 
(Logic Console)
code_vault.py      # Subclass for Puzzle 3 
(Final Security Lock)
game_system.py     # Polymorphic game engine, progress tracker, and attempt logger
main.py            # Interactive 4-option main menu entry point
README.md          # Project documentation