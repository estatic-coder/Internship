# Rule-Based AI Chatbot
# chatbot.py

print("=" * 35)
print("     STUDENT ASSISTANT CHATBOT")
print("=" * 35)
print("Type 'help' to see available commands.")
print("Type 'bye' to exit.\n")

while True:
    user = input("You: ").lower().strip()

    if user in ["hi", "hello", "hey"]:
        print("Bot: Hello! How can I help you today?")

    elif user == "how are you":
        print("Bot: I'm doing great! Thanks for asking.")

    elif user in ["what is your name", "who are you"]:
        print("Bot: I am StudentBot, your rule-based AI assistant.")

    elif "machine learning" in user:
        print("""
Bot: Machine Learning Roadmap
1. Learn Python
2. Learn NumPy
3. Learn Pandas
4. Learn Scikit-Learn
5. Build Projects
6. Learn Deep Learning
        """)
    elif "python" in user:
        print("""
Bot: Python Learning Path
1. Variables
2. Loops
3. Functions
4. OOP
5. File Handling
6. Libraries
        """)
    elif "artificial intelligence" in user or user == "ai":
        print("""
Bot: AI consists of:
- Machine Learning
- Deep Learning
- Natural Language Processing
- Computer Vision
- Robotics
        """)

    elif "placement" in user:
        print("""
Bot: Placement Preparation Tips
1. Learn DSA
2. Practice LeetCode
3. Build Projects
4. Learn System Design Basics
5. Prepare for Interviews
        """)

    # Attendance Calculator
    elif user == "attendance":

        attended = int(input("Enter attended classes: "))
        total = int(input("Enter total classes: "))

        if total > 0:
            percentage = (attended / total) * 100
            print(f"Bot: Your attendance is {percentage:.2f}%")
        else:
            print("Bot: Total classes cannot be zero.")
    elif user == "cgpa":

        total_points = float(input("Enter total grade points: "))
        total_credits = float(input("Enter total credits: "))

        if total_credits > 0:
            cgpa = total_points / total_credits
            print(f"Bot: Your CGPA is {cgpa:.2f}")
        else:
            print("Bot: Credits cannot be zero.")

    # Help Menu
    elif user == "help":
        print("""
Available Commands
------------------
hello
how are you
what is your name
machine learning
python
ai
placement
attendance
cgpa
joke
help
bye
        """)

    # Exit
    elif user in ["bye", "exit", "quit"]:
        print("Bot: Goodbye! Have a great day.")
        break

    # Unknown Input
    else:
        print("Bot: Sorry, I don't understand that command. Type 'help' to see available commands.")