print("=" * 50)
print("🤖 Welcome to Rule-Based AI Chatbot")
print("Type 'help' to see available commands.")
print("Type 'bye' to exit.")
print("=" * 50)

while True:

    user = input("\nYou: ").strip().lower()

    if user in ["bye", "exit", "quit"]:
        print("Bot: Goodbye! Have a great day. 👋")
        break

    elif user in ["hi", "hello", "hey"]:
        print("Bot: Hello! Nice to meet you.")

    elif user == "how are you":
        print("Bot: I'm doing great! Thanks for asking.")

    elif user == "what is your name":
        print("Bot: My name is RuleBot.")

    elif user == "what is ai":
        print("Bot: AI stands for Artificial Intelligence.")

    elif user == "what is python":
        print("Bot: Python is a popular programming language.")

    elif user == "help":
        print("""
Available Commands
------------------
hi
hello
hey
how are you
what is your name
what is ai
what is python
bye
        """)

    else:
        print("Bot: Sorry, I don't understand that.")
        