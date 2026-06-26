# Student Assistant Chatbot

A rule-based AI chatbot designed to assist students with learning resources, placement preparation tips, and academic calculations.

## Features

- **Interactive Chat**: Friendly conversational interface for student assistance
- **Learning Paths**: Provides structured learning roadmaps for:
  - Python programming
  - Machine Learning
  - Artificial Intelligence
- **Placement Prep**: Offers placement preparation strategies and tips
- **Academic Tools**:
  - Attendance percentage calculator
  - CGPA calculator
- **Help Command**: Quick reference for all available commands

## Prerequisites

- Python 3.x

## Installation

1. Clone or download this repository
2. Navigate to the project directory:
   ```bash
   cd "path/to/week 1"
   ```

## How to Run

Run the chatbot using Python:

```bash
python chatbot.py
```

The chatbot will start with a welcome message and prompt for user input.

## Available Commands

| Command | Description |
|---------|-------------|
| `hello`, `hi`, `hey` | Greeting responses |
| `how are you` | Bot status check |
| `what is your name`, `who are you` | Bot introduction |
| `machine learning` | ML learning roadmap |
| `python` | Python learning path |
| `ai` | AI field overview |
| `placement` | Placement preparation tips |
| `attendance` | Calculate attendance percentage |
| `cgpa` | Calculate CGPA |
| `help` | Display all available commands |
| `bye` | Exit the chatbot |

## Example Usage

```
=====================================
     STUDENT ASSISTANT CHATBOT
=====================================
Type 'help' to see available commands.
Type 'bye' to exit.

You: hello
Bot: Hello! How can I help you today?

You: python
Bot: Python Learning Path
1. Variables
2. Loops
3. Functions
4. OOP
5. File Handling
6. Libraries

You: attendance
Enter attended classes: 30
Enter total classes: 35
Bot: Your attendance is 85.71%

You: bye
```

## Project Structure

```
week 1/
├── chatbot.py       # Main chatbot application
└── readme.md        # Project documentation
```

## Author

Created as part of an internship program (Week 1)

## License

MIT License
