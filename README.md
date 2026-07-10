# DecodeBot Assistant

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python&logoColor=white)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Offline](https://img.shields.io/badge/Internet-Not%20Required-success)]()
[![Dependencies](https://img.shields.io/badge/Dependencies-Zero-brightgreen)](requirements.txt)
[![Rule-Based AI](https://img.shields.io/badge/AI-Rule--Based-orange)]()

> A beginner-friendly, offline rule-based chatbot built with pure Python — no machine learning, no APIs, no external libraries.

**DecodeLabs Artificial Intelligence Internship — Project 1**

---

## Demo

<!-- Replace with your GIF once recorded -->
<!-- ![DecodeBot Demo](assets/gifs/demo.gif) -->

> **Tip:** Record a 15–30 second terminal demo and save it as `assets/gifs/demo.gif`, then uncomment the line above.

### Screenshots

| Welcome Banner | Help Command | Conversation |
|:---:|:---:|:---:|
| ![Welcome](assets/screenshots/welcome-banner.png) | ![Help](assets/screenshots/help-command.png) | ![Chat](assets/screenshots/conversation-demo.png) |

*Add your screenshots to `assets/screenshots/` — see [Screenshots Guide](#screenshots--demo-assets) below.*

---

## About

DecodeBot Assistant is a **rule-based AI chatbot** that responds to predefined commands using dictionaries and simple control flow. It demonstrates how intelligent conversational behavior can be built with clean Python logic — without neural networks, cloud APIs, or third-party packages.

Perfect for learning:
- Python fundamentals
- Dictionary-driven design
- Modular project structure
- Terminal UI with ANSI colors

---

## Features

| Feature | Description |
|---|---|
| ASCII Banner | Professional startup screen with branding |
| Dictionary Logic | Command matching via `dict.get()` — no long if-elif chains |
| Input Sanitization | Every input normalized with `.lower().strip()` |
| Random Responses | Greetings, goodbyes, jokes, and quotes vary each time |
| Live Date/Time | Real-time answers using `datetime` |
| Conversation Counter | Tracks `Question #1`, `Question #2`, ... |
| Colorful Terminal UI | ANSI escape codes for modern CLI styling |
| Graceful Fallback | Unknown commands return a friendly message |
| 100% Offline | Python standard library only |

### Supported Commands

| Category | Commands |
|---|---|
| Greetings | `hello`, `hi`, `hey`, `good morning`, `good evening` |
| Help | `help` |
| About | `what is your name`, `who are you` |
| AI Topics | `what is ai`, `what is machine learning`, `what is python` |
| Company | `what is decodelabs` |
| Date/Time | `date`, `time`, `what is the date`, `what is the time` |
| Thanks | `thank you`, `thanks` |
| Fun | `joke`, `tell me a joke`, `motivation`, `motivate me`, `quote` |
| Exit | `bye`, `goodbye`, `exit`, `quit` |

---

## Project Structure

```text
Decode-Chat-box-/
│
├── chatbot.py              # Main entry point & conversation loop
├── responses.py            # Command map, static & random responses
├── utils.py                # ASCII banner, colors, formatting helpers
│
├── assets/
│   ├── screenshots/        # PNG screenshots for README
│   └── gifs/               # Terminal demo GIF
│
├── .gitignore
├── LICENSE
├── README.md
└── requirements.txt
```

---

## Getting Started

### Prerequisites

- [Python 3.8+](https://www.python.org/downloads/) installed

### Installation

```bash
git clone https://github.com/HamzaAliKhan794/Decode-Chat-box-.git
cd Decode-Chat-box-
```

No `pip install` required — zero external dependencies.

### Run

```bash
python chatbot.py
```

---

## Example Output

```text
====================================================
  ____            _       _           ____        _
 |  _ \  ___  ___| | __ _| |__   ___ | __ )  ___ | |_
 | | | |/ _ \/ __| |/ _` | '_ \ / _ \|  _ \ / _ \| __|
 | |_| |  __/ (__| | (_| | |_) |  __/| |_) | (_) | |_ |
 |____/ \___|\___|_|\__,_|_.__/ \___||____/ \___/ \__|

 Rule-Based AI Assistant  |  DecodeLabs Internship
====================================================

+------------------ Quick Start -------------------+
| Type "help" to see all available commands.       |
| Type "bye" to exit the chatbot.                  |
+--------------------------------------------------+

  >> You: hello
+ Question #1 -------------------------------------+

+------------------- DecodeBot --------------------+
| Hi there! Ask me anything from the help menu.    |
+--------------------------------------------------+

  >> You: bye

+------------------- DecodeBot --------------------+
| Goodbye! It was great chatting with you.         |
+--------------------------------------------------+
```

---

## How It Works

```text
User Input  →  .lower().strip()  →  COMMAND_MAP lookup  →  Response
                     │                      │
                     │                      ├── Random pool (greetings, jokes)
                     │                      ├── Static dict (help, about, AI)
                     │                      ├── datetime (date/time)
                     │                      └── Unknown fallback
```

1. User types a command in the terminal
2. Input is normalized to lowercase and trimmed
3. `COMMAND_MAP` dictionary finds the matching response type
4. Bot returns a static, random, or dynamic reply
5. Loop continues until `bye`, `exit`, `quit`, or `goodbye`

---

## Screenshots & Demo Assets

Place your media files here:

| File | What to capture |
|---|---|
| `assets/screenshots/welcome-banner.png` | Startup ASCII banner + Quick Start box |
| `assets/screenshots/help-command.png` | Full `help` command output in the message box |
| `assets/screenshots/conversation-demo.png` | 3–4 commands in one session |
| `assets/screenshots/exit-goodbye.png` | Farewell message and session end screen |
| `assets/gifs/demo.gif` | 15–30 sec screen recording of a full chat session |

**Windows:** `Win + Shift + S` to screenshot, or use [ShareX](https://getsharex.com/) to record GIFs.

---

## Skills Learned

- Python variables, loops, conditionals, and functions
- Dictionary-based logic with `.get()` for safe lookups
- Modular code organization across multiple files
- String normalization and input handling
- `datetime` and `random` from the standard library
- Terminal UI design with ANSI escape codes
- Writing clean, interview-ready Python projects

---

## Future Improvements

- [ ] Fuzzy command matching (`"hi there"` → greeting)
- [ ] Conversation history saved to a text file
- [ ] JSON-based command configuration
- [ ] Simple quiz mode
- [ ] Multilingual responses (English + Hindi)
- [ ] Unit tests with `unittest`

---

## Author

**Hamza** — DecodeLabs AI Intern

- GitHub: [@HamzaAliKhan794](https://github.com/HamzaAliKhan794)
- Project: Internship Project 1 — Rule-Based AI Chatbot

---

## License

This project is licensed under the [MIT License](LICENSE).
