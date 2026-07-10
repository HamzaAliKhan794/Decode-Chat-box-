"""
utils.py - Helper functions for the Rule-Based Chatbot.

This module keeps the main chatbot logic clean by handling:
- Terminal colors (ANSI escape codes)
- ASCII banner and separator formatting
- Date/time formatting
"""

from datetime import datetime


# ---------------------------------------------------------------------------
# ANSI Color Codes (no external packages required)
# These special character sequences change text color in the terminal.
# ---------------------------------------------------------------------------
RESET = "\033[0m"
BOLD = "\033[1m"
DIM = "\033[2m"
ITALIC = "\033[3m"

BLACK = "\033[30m"
RED = "\033[31m"
GREEN = "\033[32m"
YELLOW = "\033[33m"
BLUE = "\033[34m"
MAGENTA = "\033[35m"
CYAN = "\033[36m"
WHITE = "\033[37m"

BRIGHT_CYAN = "\033[96m"
BRIGHT_GREEN = "\033[92m"
BRIGHT_YELLOW = "\033[93m"
BRIGHT_MAGENTA = "\033[95m"
BRIGHT_BLUE = "\033[94m"

# Standard width used for banners, separators, and message boxes.
BOX_WIDTH = 52


# ---------------------------------------------------------------------------
# ASCII Art Banner
# ---------------------------------------------------------------------------
ASCII_LOGO = r"""
  ____            _       _           ____        _
 |  _ \  ___  ___| | __ _| |__   ___ | __ )  ___ | |_
 | | | |/ _ \/ __| |/ _` | '_ \ / _ \|  _ \ / _ \| __|
 | |_| |  __/ (__| | (_| | |_) |  __/| |_) | (_) | |_
 |____/ \___|\___|_|\__,_|_.__/ \___||____/ \___/ \__|
"""


def colorize(text: str, color: str) -> str:
    """
    Wrap text with an ANSI color code and reset at the end.

    Args:
        text: The message to color.
        color: An ANSI color constant (e.g., CYAN, GREEN).

    Returns:
        Colored text safe to print in a terminal.
    """
    return f"{color}{text}{RESET}"


def _repeat_char(char: str, length: int) -> str:
    """Build a line of repeated characters."""
    return char * length


def print_separator(char: str = "=", length: int = BOX_WIDTH, color: str = DIM) -> None:
    """Print a horizontal line to visually separate sections."""
    print(colorize(_repeat_char(char, length), color))


def print_box_top(title: str = "", color: str = CYAN) -> None:
    """Print the top border of a styled message box."""
    if title:
        label = f" {title} "
        dash_count = BOX_WIDTH - len(label) - 2
        left_dashes = dash_count // 2
        right_dashes = dash_count - left_dashes
        line = f"+{_repeat_char('-', left_dashes)}{label}{_repeat_char('-', right_dashes)}+"
    else:
        line = f"+{_repeat_char('-', BOX_WIDTH - 2)}+"
    print(colorize(line, color))


def print_box_bottom(color: str = CYAN) -> None:
    """Print the bottom border of a styled message box."""
    line = f"+{_repeat_char('-', BOX_WIDTH - 2)}+"
    print(colorize(line, color))


def _wrap_text(text: str, width: int) -> list[str]:
    """Wrap long text into multiple lines that fit inside the message box."""
    if not text:
        return [""]

    wrapped_lines = []
    for paragraph in text.splitlines():
        words = paragraph.split()
        if not words:
            wrapped_lines.append("")
            continue

        current_line = words[0]
        for word in words[1:]:
            candidate = f"{current_line} {word}"
            if len(candidate) <= width:
                current_line = candidate
            else:
                wrapped_lines.append(current_line)
                current_line = word

        wrapped_lines.append(current_line)

    return wrapped_lines


def print_box_line(text: str = "", color: str = WHITE) -> None:
    """Print a single line inside a styled message box."""
    inner_width = BOX_WIDTH - 4
    visible_text = text[:inner_width]
    padding = inner_width - len(visible_text)
    line = f"| {visible_text}{' ' * padding} |"
    print(colorize(line, color))


def print_banner() -> None:
    """Display a modern ASCII welcome banner when the chatbot starts."""
    print()
    print_separator("=", BOX_WIDTH, BRIGHT_CYAN)

    for line in ASCII_LOGO.strip("\n").splitlines():
        print(colorize(line, BOLD + BRIGHT_CYAN))

    subtitle = "Rule-Based AI Assistant  |  DecodeLabs Internship"
    padding = max((BOX_WIDTH - len(subtitle)) // 2, 0)
    print(colorize(" " * padding + subtitle, BOLD + WHITE))

    print_separator("=", BOX_WIDTH, BRIGHT_CYAN)
    print()

    print_box_top("Quick Start", BRIGHT_BLUE)
    print_box_line('Type "help" to see all available commands.', BRIGHT_YELLOW)
    print_box_line('Type "bye" to exit the chatbot.', BRIGHT_YELLOW)
    print_box_bottom(BRIGHT_BLUE)
    print()


def print_turn_separator() -> None:
    """Print a light separator between conversation turns."""
    print()
    print_separator("-", BOX_WIDTH, DIM)
    print()


def prompt_user() -> str:
    """Display a styled input prompt for the user."""
    return input(colorize("  >> You: ", BOLD + BRIGHT_BLUE))


def print_question_number(count: int) -> None:
    """Display the current conversation counter as a badge."""
    badge = f" Question #{count} "
    line = f"+{badge}{_repeat_char('-', BOX_WIDTH - len(badge) - 2)}+"
    print(colorize(line, BOLD + BRIGHT_MAGENTA))


def print_bot(message: str) -> None:
    """Print a chatbot response inside a clean, modern message box."""
    inner_width = BOX_WIDTH - 4
    print()
    print_box_top("DecodeBot", BRIGHT_GREEN)

    for line in _wrap_text(message, inner_width):
        print_box_line(line, WHITE)

    print_box_bottom(BRIGHT_GREEN)
    print()


def print_bot_inline(message: str) -> None:
    """Print a short bot message without a full box (for hints)."""
    prefix = colorize("  DecodeBot: ", BOLD + BRIGHT_GREEN)
    print(prefix + message)


def print_farewell() -> None:
    """Display a clean closing screen when the session ends."""
    print()
    print_separator("=", BOX_WIDTH, BRIGHT_CYAN)
    print(colorize("  Session ended. Thank you for using DecodeBot!", BOLD + BRIGHT_CYAN))
    print(colorize("  Keep learning. Keep building. See you soon!", DIM + WHITE))
    print_separator("=", BOX_WIDTH, BRIGHT_CYAN)
    print()


def get_current_datetime() -> str:
    """
    Return the current date and time as a readable string.

    Uses Python's built-in datetime module (standard library).
    """
    now = datetime.now()
    return now.strftime("Today is %A, %B %d, %Y. The current time is %I:%M %p.")
