"""
chatbot.py - Main entry point for DecodeBot Assistant.

This file runs the conversation loop:
1. Show welcome banner
2. Read user input
3. Normalize input (lower + strip)
4. Match commands using dictionaries
5. Respond and repeat until exit command
"""

from responses import (
    COMMAND_MAP,
    EXIT_COMMANDS,
    get_random_response,
    get_static_response,
)
from utils import (
    get_current_datetime,
    print_banner,
    print_bot,
    print_bot_inline,
    print_farewell,
    print_question_number,
    print_turn_separator,
    prompt_user,
)


def generate_response(user_input: str) -> str:
    """
    Decide what the chatbot should say for a given command.

    Uses dictionary lookup instead of long if-elif chains.

    Args:
        user_input: Normalized user text (lowercase and stripped).

    Returns:
        The chatbot's reply as a string.
    """
    # Step 1: Find which response category this input belongs to.
    response_key = COMMAND_MAP.get(user_input)

    # Step 2: Handle unknown commands gracefully.
    if response_key is None:
        return get_static_response("unknown")

    # Step 3: Commands that need random responses.
    if response_key in {"greeting", "joke", "motivation"}:
        return get_random_response(response_key)

    # Step 4: Date/time is generated dynamically.
    if response_key == "datetime":
        return get_current_datetime()

    # Step 5: All other commands use fixed dictionary responses.
    return get_static_response(response_key)


def run_chatbot() -> None:
    """
    Start the chatbot and keep it running until the user exits.

    Exit words: bye, goodbye, exit, quit
    """
    print_banner()

    question_count = 0

    # Infinite conversation loop (until user types an exit command).
    while True:
        print_turn_separator()

        # Get and sanitize user input as required by project specs.
        user_input = prompt_user().lower().strip()

        # Ignore empty input and ask again.
        if not user_input:
            print_bot_inline("Please type a command. Type 'help' to see options.")
            continue

        # Exit only when user types one of the allowed farewell commands.
        if user_input in EXIT_COMMANDS:
            print_bot(get_random_response("goodbye"))
            print_farewell()
            break

        # Increase and display conversation counter.
        question_count += 1
        print_question_number(question_count)

        # Generate and print chatbot response.
        bot_reply = generate_response(user_input)
        print_bot(bot_reply)


def main() -> None:
    """Program entry point."""
    run_chatbot()


if __name__ == "__main__":
    main()
