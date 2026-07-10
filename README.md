# DecodeBot Assistant

[![Python 3.8+](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python&logoColor=white)](https://www.python.org/)
[![Offline](https://img.shields.io/badge/Internet-Not%20Required-success)]()
[![Dependencies](https://img.shields.io/badge/Dependencies-None-brightgreen)]()

A simple rule-based chatbot built in Python for my DecodeLabs AI Internship (Project 1).

The bot runs in the terminal, responds to predefined commands using dictionaries, and works completely offline — no machine learning, no APIs, and no external packages.

---

## What it does

- Accepts user input in a continuous loop until you type `bye`, `exit`, `quit`, or `goodbye`
- Normalizes input with `.lower().strip()`
- Matches commands using a dictionary (`COMMAND_MAP`) instead of long if-elif chains
- Handles unknown commands with a fallback message
- Shows a conversation counter (`Question #1`, `Question #2`, ...)
- Displays date/time, jokes, motivational quotes, and AI-related answers

---

## Commands

| Category | Examples |
|---|---|
| Greetings | `hello`, `hi`, `hey`, `good morning` |
| Help | `help` |
| About | `who are you`, `what is your name` |
| AI topics | `what is ai`, `what is machine learning`, `what is python` |
| Company | `what is decodelabs` |
| Date/Time | `date`, `time` |
| Fun | `joke`, `motivation`, `quote` |
| Thanks | `thank you`, `thanks` |
| Exit | `bye`, `goodbye`, `exit`, `quit` |

---

## Project structure

```
Decode-Chat-box-/
├── chatbot.py       # Main program and conversation loop
├── responses.py     # Command map and bot replies
├── utils.py         # Terminal UI (banner, colors, formatting)
├── assets/
│   ├── screenshots/ # Project screenshots
│   └── gifs/        # Demo recordings
├── requirements.txt
└── README.md
```

---

## How to run

**Requirements:** Python 3.8 or higher

```bash
git clone https://github.com/HamzaAliKhan794/Decode-Chat-box-.git
cd Decode-Chat-box-
python chatbot.py
```

No installation needed. Everything uses the Python standard library.

---

## Sample output

```
====================================================
  ____            _       _           ____        _
 |  _ \  ___  ___| | __ _| |__   ___ | __ )  ___ | |_
 ...
 Rule-Based AI Assistant  |  DecodeLabs Internship
====================================================

  >> You: hello
+ Question #1 -------------------------------------+

+------------------- DecodeBot --------------------+
| Hi there! Ask me anything from the help menu.    |
+--------------------------------------------------+

  >> You: bye
DecodeBot: Goodbye! It was great chatting with you.
```

---

## How it works

1. User types a command
2. Input is converted to lowercase and trimmed
3. `COMMAND_MAP` finds the matching response type
4. Bot returns a fixed, random, or live (date/time) reply
5. Loop repeats until an exit command is entered

---

## What I learned

- Python loops, functions, and dictionaries
- Separating code into multiple files (`chatbot.py`, `responses.py`, `utils.py`)
- Using `.get()` for safe dictionary lookups
- Input handling and string methods
- `datetime` and `random` modules
- Terminal styling with ANSI color codes

---

## Possible improvements

- Fuzzy matching for similar inputs (e.g. `hi there`)
- Save chat history to a file
- Load commands from a JSON file
- Add a quiz mode
- Write unit tests

---

## Author

Built as **Project 1** for the DecodeLabs AI Internship.

GitHub: [HamzaAliKhan794](https://github.com/HamzaAliKhan794)
