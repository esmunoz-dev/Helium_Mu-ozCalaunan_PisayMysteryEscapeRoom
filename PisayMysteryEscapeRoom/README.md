Simple Class Structure
#pisay escape room - developer A

+------------------------------------------+

|         EscapePuzzle (Abstract)          |
|            escape_puzzle.py              |
+------------------------------------------+

| - __solution : str                       |
| - __attempts : int                       |
| + title : str                            |
| + is_solved : bool                       |
+------------------------------------------+

| + check_answer(guess) : bool             |
| + is_locked_out() : bool                 |
| + display_puzzle()   [Abstract]          |
+------------------------------------------+
                     |
                     |
      +--------------+--------------+

      |              |              |
+------------+ +------------+ +------------+

|CipherPuzzle| |LogicPuzzle | | CodeVault  |
| cipher_... | | logic_...  | | code_...   |
+------------+ +------------+ +------------+

| + shift    | | + equation | | + clues    |
+------------+ +------------+ +------------+

| + display_ | | + display_ | | + display_ |
|   puzzle() | |   puzzle() | |   puzzle() |
+------------+ +------------+ +------------+
                     |
                     v
+------------------------------------------+

|               GameSystem                 |
|              game_system.py              |
+------------------------------------------+

| - __puzzles : list                       |
| - __current_index : int                  |
+------------------------------------------+

| + start_game()                           |
| + next_puzzle()                          |
+------------------------------------------+