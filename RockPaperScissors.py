import random

# ─────────────────────────────────────────────
#  Rock-Paper-Scissors  ·  Console Edition
# ─────────────────────────────────────────────

CHOICES   = ["rock", "paper", "scissors"]
EMOJI     = {"rock": "🪨", "paper": "📄", "scissors": "✂️"}
# wins[a] = b  means  a beats b
WINS      = {"rock": "scissors", "paper": "rock", "scissors": "paper"}

BANNER = r"""
  |\_/|            
 / @ @ \      Rock · Paper · Scissors
( > º < )         by Python ✨
 `>>x<<´       
 /  O  \
"""


def colored(text: str, code: str) -> str:
    """Wrap text in ANSI color codes."""
    codes = {
        "red":    "\033[91m",
        "green":  "\033[92m",
        "yellow": "\033[93m",
        "cyan":   "\033[96m",
        "bold":   "\033[1m",
        "reset":  "\033[0m",
    }
    return f"{codes.get(code, '')}{text}{codes['reset']}"


def display_scoreboard(scores: dict, round_num: int) -> None:
    """Print a formatted scoreboard."""
    print("\n" + "─" * 36)
    print(colored(f"  📊  SCOREBOARD  —  Round {round_num}", "bold"))
    print("─" * 36)
    print(f"  👤 You    : {colored(str(scores['player']), 'green')} wins")
    print(f"  🤖 Computer: {colored(str(scores['computer']), 'red')} wins")
    print(f"  🤝 Ties   : {scores['tie']}")
    print("─" * 36)


def get_user_choice() -> str:
    """Prompt user and return a validated choice."""
    prompt = (
        "\n  Choose your weapon:\n"
        "  [1] 🪨  Rock\n"
        "  [2] 📄  Paper\n"
        "  [3] ✂️  Scissors\n"
        "  [q] 🚪  Quit\n"
        "\n  Your choice: "
    )
    mapping = {"1": "rock", "2": "paper", "3": "scissors",
               "rock": "rock", "paper": "paper", "scissors": "scissors"}

    while True:
        raw = input(prompt).strip().lower()
        if raw == "q":
            return "quit"
        if raw in mapping:
            return mapping[raw]
        print(colored("  ⚠️  Invalid input. Enter 1, 2, 3 or q.", "yellow"))


def determine_result(player: str, computer: str) -> str:
    """Return 'win', 'lose', or 'tie'."""
    if player == computer:
        return "tie"
    return "win" if WINS[player] == computer else "lose"


def play_round(scores: dict, round_num: int) -> bool:
    """
    Play a single round.
    Returns False when the user wants to quit, True otherwise.
    """
    print(colored(f"\n  ╔══════  Round {round_num}  ══════╗", "cyan"))

    player_choice = get_user_choice()
    if player_choice == "quit":
        return False

    computer_choice = random.choice(CHOICES)

    # ── Show both choices ──────────────────────
    print(f"\n  You chose     → {EMOJI[player_choice]}  {player_choice.capitalize()}")
    print(f"  Computer chose → {EMOJI[computer_choice]}  {computer_choice.capitalize()}")

    # ── Determine & display result ─────────────
    result = determine_result(player_choice, computer_choice)

    if result == "win":
        scores["player"] += 1
        msg = colored(
            f"  🎉  {EMOJI[player_choice]} beats {EMOJI[computer_choice]}  —  YOU WIN!", "green"
        )
    elif result == "lose":
        scores["computer"] += 1
        msg = colored(
            f"  💀  {EMOJI[computer_choice]} beats {EMOJI[player_choice]}  —  YOU LOSE!", "red"
        )
    else:
        scores["tie"] += 1
        msg = colored("  🤝  Same choice  —  IT'S A TIE!", "yellow")

    print(f"\n{msg}")
    return True


def ask_play_again() -> bool:
    """Ask if the user wants another round."""
    while True:
        ans = input("\n  Play again? [y / n]: ").strip().lower()
        if ans in ("y", "yes"):
            return True
        if ans in ("n", "no"):
            return False
        print(colored("  ⚠️  Please enter y or n.", "yellow"))


def show_final_summary(scores: dict, total_rounds: int) -> None:
    """Print end-of-game summary and declare overall winner."""
    print("\n" + "═" * 36)
    print(colored("  🏁  GAME OVER  —  Final Results", "bold"))
    print("═" * 36)
    print(f"  Total rounds played : {total_rounds}")
    print(f"  👤 Your wins        : {scores['player']}")
    print(f"  🤖 Computer wins    : {scores['computer']}")
    print(f"  🤝 Ties             : {scores['tie']}")
    print("─" * 36)

    if scores["player"] > scores["computer"]:
        print(colored("  🏆  Overall Winner: YOU! Congratulations!", "green"))
    elif scores["computer"] > scores["player"]:
        print(colored("  🤖  Overall Winner: Computer. Better luck next time!", "red"))
    else:
        print(colored("  🤝  It's an overall TIE! Great match!", "yellow"))

    print("═" * 36)
    print("\n  Thanks for playing! 👋\n")


def main() -> None:
    print(colored(BANNER, "cyan"))
    print("  Welcome to Rock-Paper-Scissors!")
    print("  First to outsmart the computer wins the glory.\n")

    scores     = {"player": 0, "computer": 0, "tie": 0}
    round_num  = 1
    keep_going = True

    while keep_going:
        played = play_round(scores, round_num)
        if not played:          # user typed 'q'
            break

        display_scoreboard(scores, round_num)
        round_num += 1
        keep_going = ask_play_again()

    show_final_summary(scores, round_num - 1)


if __name__ == "__main__":
    main()