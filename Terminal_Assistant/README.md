# Terminal Assistant

## Project Overview

The Terminal Assistant is a rule-based conversational application developed using Python.

It runs in the terminal and interacts with users by identifying their intentions through predefined keywords and regular expressions.

The assistant uses a JSON file to manage its responses and maintains basic conversational information during an active session.

## Features

- **Greeting Recognition:** Responds to common greetings.
- **Intent Recognition:** Identifies user intentions using regular expressions.
- **Input Normalization:** Converts input to lowercase and removes unnecessary punctuation and whitespace.
- **Name Recognition:** Extracts and remembers the user's name during a conversation.
- **Conversational Memory:** Retrieves previously provided information within the active session.
- **Help Command:** Explains the assistant's available functions.
- **Unknown Input Handling:** Provides fallback responses when an input is not recognized.
- **Empty Input Validation:** Prevents empty messages from being processed.
- **JSON Response Management:** Loads predefined responses from an external JSON file.
- **Error Handling:** Handles missing files, invalid JSON formatting and other file-related errors.
- **Message Counter:** Tracks the number of valid messages exchanged.
- **Graceful Exit:** Supports commands such as `bye`, `goodbye`, `exit` and `quit`.

## Technologies Used

- Python 3
- Regular Expressions (`re`)
- JSON (`json`)
- Pathlib (`pathlib`)

## Project Structure

```text
Terminal_Assistant/
│
├── chatbot.py
├── responses.json
└── README.md
```

## Requirements

- Python 3 installed on your computer.
- A code editor or terminal for running the application.

No external Python packages are required.

## Installation and Setup

1. Clone or download the repository.
2. Open the project directory.
3. Navigate to the internship project folder.
4. Ensure that `chatbot.py` and `responses.json` are inside the `Terminal_Assistant` directory.

## How to Run

From the main internship project directory, execute:

```bash
python "Terminal_Assistant/chatbot.py"
```

Alternatively, navigate into the `Terminal_Assistant` directory and execute:

```bash
python chatbot.py
```

## Example Interaction

```text
====================================
       TERMINAL ASSISTANT
====================================

Hello! I'm your personal terminal assistant.
Type 'help' to see what I can do.
Type 'bye' to end the conversation.

You: Hello
Assistant: Hello! It's nice to meet you. How can I help?

You: My name is Ndukwe
Assistant: Nice to meet you, Ndukwe!

You: Do you remember my name?
Assistant: Your name is Ndukwe.

You: Thank you
Assistant: You're welcome! I'm happy to help.

You: Bye
Assistant: Goodbye! Have a productive day.
Messages exchanged: 5
```

## Error Handling

The application includes safeguards for common errors, including:

- Missing `responses.json` file.
- Invalid JSON formatting.
- Missing required response keys.
- Invalid JSON data structure.
- Other file-related errors.
- Empty user input.
- Keyboard interruption and closed input streams.

## Current Limitations

- The assistant uses predefined rules and responses rather than artificial intelligence.
- Conversational memory is temporary and resets when the application restarts.
- Name extraction currently supports simple, single-word names.
- The assistant only recognizes the intents defined in its source code.

## Learning Outcomes

This project demonstrates practical understanding of:

- Python functions and modular programming.
- Dictionaries and data structures.
- Conditional statements and loops.
- Regular expressions and text processing.
- JSON data handling.
- File handling using pathlib.
- Exception handling.
- Input validation.
- Basic conversational state management.

## Author

**Ndukwe Amaogu Ukaku**

Python Programming Internship Project – Datheon