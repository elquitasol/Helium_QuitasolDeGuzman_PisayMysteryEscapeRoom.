from cipher_puzzle import CipherPuzzle
from logic_puzzle import LogicPuzzle
from code_vault import CodeVault


# Create the puzzle objects in the required order.
cipher_terminal = CipherPuzzle()
logic_console = LogicPuzzle()
final_vault = CodeVault()

escape_puzzles = [cipher_terminal, logic_console, final_vault]


def run_puzzle(puzzle):
    if puzzle.get_status():
        print("This puzzle has already been solved.")
        return False

    if puzzle.is_locked_out():
        print("SECURITY LOCKED: You have used all three attempts.")
        return False

    puzzle.display_puzzle()
    user_answer = input("\nEnter your answer: ")

    correct = puzzle.check_answer(user_answer)

    if correct:
        print("\nCorrect! Puzzle solved.")
    else:
        print("\nIncorrect answer.")
        attempts = puzzle.get_attempts()
        remaining = 3 - attempts
        print(f"Incorrect attempts: {attempts}/3")
        print(f"Remaining attempts: {remaining}")

        if puzzle.is_locked_out():
            print("SECURITY WARNING: This puzzle is now LOCKED.")

    return correct


def get_current_puzzle():
    for puzzle in escape_puzzles:
        if not puzzle.get_status():
            return puzzle
    return None


def view_progress():
    print("\n===== PUZZLE PROGRESS =====")
    first_unsolved_found = False

    for index, puzzle in enumerate(escape_puzzles, start=1):
        if puzzle.get_status():
            status = "SOLVED"
        elif not first_unsolved_found:
            first_unsolved_found = True
            if puzzle.is_locked_out():
                status = "SECURITY LOCKED"
            else:
                status = "AVAILABLE"
        else:
            status = "LOCKED"

        print(f"{index}. {puzzle.puzzle_name} - {status}")


def view_attempts():
    print("\n===== INCORRECT ATTEMPTS =====")
    total = 0

    for puzzle in escape_puzzles:
        attempts = puzzle.get_attempts()
        print(f"{puzzle.puzzle_name}: {attempts}")
        total += attempts

    print("------------------------------")
    print(f"Total Incorrect Attempts: {total}")


def solve_current_puzzle():
    puzzle = get_current_puzzle()

    if puzzle is None:
        print("\n===== ESCAPE SUCCESSFUL! =====")
        print("You have unlocked the laboratory!")
        return

    if puzzle.is_locked_out():
        print("\nSECURITY LOCKED!")
        print("You cannot continue because this puzzle has reached three incorrect attempts.")
        return

    correct = run_puzzle(puzzle)

    if correct:
        next_puzzle = get_current_puzzle()

        if next_puzzle is None:
            print("\n===== ESCAPE SUCCESSFUL! =====")
            print("You have unlocked the laboratory!")
        else:
            print(f"Next puzzle available: {next_puzzle.puzzle_name}")
