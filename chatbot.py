# Rule-Based Chatbot

print("🤖 ChatBot: Hello! I am a simple chatbot.")
print("Type 'exit' to end the chat.\n")

while True:
    user = input("You: ").lower().strip()

    if user == "hello" or user == "hi":
        print("🤖 ChatBot: Hello! How can I help you?")

    elif user == "how are you":
        print("🤖 ChatBot: I'm doing great! Thanks for asking.")

    elif user == "what is your name":
        print("🤖 ChatBot: My name is Python ChatBot.")

    elif user == "who created you":
        print("🤖 ChatBot: I was created using Python programming.")

    elif user == "what can you do":
        print("🤖 ChatBot: I can answer simple predefined questions.")

    elif user == "bye":
        print("🤖 ChatBot: Goodbye! Have a nice day.")
        break

    elif user == "exit":
        print("🤖 ChatBot: Chat ended.")
        break

    elif "time" in user:
        from datetime import datetime
        current_time = datetime.now().strftime("%H:%M:%S")
        print("🤖 ChatBot: Current time is", current_time)

    elif "date" in user:
        from datetime import datetime
        current_date = datetime.now().strftime("%d-%m-%Y")
        print("🤖 ChatBot: Today's date is", current_date)

    elif "python" in user:
        print("🤖 ChatBot: Python is a popular programming language.")

    elif "thank you" in user or "thanks" in user:
        print("🤖 ChatBot: You're welcome!")

    else:
        print("🤖 ChatBot: Sorry, I don't understand that. Please try another question.")