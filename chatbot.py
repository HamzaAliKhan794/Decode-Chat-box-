"""Main entry point for the DecodeBot chatbot."""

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
    """Return the correct bot reply for a normalized command."""
    response_key = COMMAND_MAP.get(user_input)

    if response_key is None:
        return get_static_response("unknown")

    if response_key in {"greeting", "joke", "motivation"}:
        return get_random_response(response_key)

    if response_key == "datetime":
        return get_current_datetime()

    return get_static_response(response_key)


def run_chatbot() -> None:
    """Run the chatbot until the user types an exit command."""
    print_banner()

    question_count = 0

    while True:
        print_turn_separator()
        user_input = prompt_user().lower().strip()

        if not user_input:
            print_bot_inline("Please type a command. Type 'help' to see options.")
            continue

        if user_input in EXIT_COMMANDS:
            print_bot(get_random_response("goodbye"))
            print_farewell()
            break

        question_count += 1
        print_question_number(question_count)
        print_bot(generate_response(user_input))


def main() -> None:
    run_chatbot()


if __name__ == "__main__":
    main()
