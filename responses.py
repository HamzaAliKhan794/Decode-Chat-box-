"""
responses.py - All chatbot responses stored as dictionaries and lists.

Keeping responses in a separate file makes the chatbot easy to update.
Instead of long if-elif chains, we use dictionaries and .get().
"""

import random


# ---------------------------------------------------------------------------
# Exit Commands
# The main loop checks these to know when to stop the program.
# ---------------------------------------------------------------------------
EXIT_COMMANDS = {"bye", "goodbye", "exit", "quit"}


# ---------------------------------------------------------------------------
# Command Map
# Maps normalized user input to a response key.
# Multiple inputs can point to the same key (e.g., "hi" and "hello").
# ---------------------------------------------------------------------------
COMMAND_MAP = {
    # Greetings
    "hello": "greeting",
    "hi": "greeting",
    "hey": "greeting",
    "good morning": "greeting",
    "good evening": "greeting",
    # Help
    "help": "help",
    # About the chatbot
    "what is your name": "about",
    "who are you": "about",
    # AI-related questions
    "what is ai": "what_is_ai",
    "what is machine learning": "what_is_ml",
    "what is python": "what_is_python",
    # Company info
    "what is decodelabs": "what_is_decodelabs",
    # Date and time
    "date": "datetime",
    "time": "datetime",
    "what is the date": "datetime",
    "what is the time": "datetime",
    # Thank you
    "thank you": "thanks",
    "thanks": "thanks",
    # Fun commands
    "joke": "joke",
    "tell me a joke": "joke",
    "motivation": "motivation",
    "motivate me": "motivation",
    "quote": "motivation",
}


# ---------------------------------------------------------------------------
# Static Responses
# Fixed text answers looked up by response key.
# ---------------------------------------------------------------------------
STATIC_RESPONSES = {
    "help": (
        "Here are the commands I understand:\n"
        "  - Greetings: hello, hi, hey, good morning, good evening\n"
        "  - About me: what is your name, who are you\n"
        "  - AI topics: what is ai, what is machine learning, what is python\n"
        "  - Company: what is decodelabs\n"
        "  - Date/Time: date, time, what is the date, what is the time\n"
        "  - Fun: joke, tell me a joke, motivation, motivate me, quote\n"
        "  - Thanks: thank you, thanks\n"
        "  - Exit: bye, goodbye, exit, quit"
    ),
    "about": (
        "My name is DecodeBot. I am a rule-based AI assistant built "
        "with Python for the DecodeLabs internship program."
    ),
    "what_is_ai": (
        "Artificial Intelligence (AI) is the ability of a computer program "
        "to mimic human-like problem solving, learning, and decision making."
    ),
    "what_is_ml": (
        "Machine Learning is a branch of AI where computers learn patterns "
        "from data instead of being explicitly programmed for every task."
    ),
    "what_is_python": (
        "Python is a popular, beginner-friendly programming language "
        "used in web development, data science, automation, and AI."
    ),
    "what_is_decodelabs": (
        "DecodeLabs is a technology company focused on practical AI education "
        "and real-world software projects for students and interns."
    ),
    "thanks": "You're welcome! Happy to help.",
    "unknown": "Sorry, I don't understand that.",
}


# ---------------------------------------------------------------------------
# Random Response Pools
# Used for greetings, goodbyes, jokes, and motivational quotes.
# ---------------------------------------------------------------------------
GREETING_RESPONSES = [
    "Hello! How can I help you today?",
    "Hi there! Ask me anything from the help menu.",
    "Hey! Welcome to DecodeBot Assistant.",
    "Good to see you! Type 'help' to explore commands.",
    "Greetings! I am ready to chat with you.",
]

GOODBYE_RESPONSES = [
    "Goodbye! It was great chatting with you.",
    "Bye! Come back anytime you need help.",
    "See you later! Keep learning and building.",
    "Take care! Thanks for using DecodeBot.",
    "Farewell! Wishing you a productive day.",
]

JOKES = [
    "Why do programmers prefer dark mode? Because light attracts bugs!",
    "Why did the Python programmer stay calm? Because they had good except handling.",
    "I told my computer I needed a break, and it said: 'No problem, I'll go to sleep.'",
    "Why do Java developers wear glasses? Because they don't C sharp.",
    "There are only 10 types of people: those who understand binary and those who don't.",
]

MOTIVATION_QUOTES = [
    "Small progress every day adds up to big results.",
    "You don't have to be great to start, but you have to start to be great.",
    "Code is like humor. When you have to explain it, it's bad.",
    "Learning never exhausts the mind.",
    "Success is the sum of small efforts repeated day in and day out.",
]


def get_random_response(response_key: str) -> str:
    """
    Return a random message for keys that have multiple possible answers.

    Args:
        response_key: One of 'greeting', 'goodbye', 'joke', or 'motivation'.

    Returns:
        A randomly selected string from the matching list.
    """
    random_pools = {
        "greeting": GREETING_RESPONSES,
        "goodbye": GOODBYE_RESPONSES,
        "joke": JOKES,
        "motivation": MOTIVATION_QUOTES,
    }

    pool = random_pools.get(response_key, [])
    return random.choice(pool) if pool else STATIC_RESPONSES["unknown"]


def get_static_response(response_key: str) -> str:
    """
    Safely fetch a fixed response using dictionary .get().

    Args:
        response_key: Key from STATIC_RESPONSES.

    Returns:
        The matching response, or the unknown fallback.
    """
    return STATIC_RESPONSES.get(response_key, STATIC_RESPONSES["unknown"])
