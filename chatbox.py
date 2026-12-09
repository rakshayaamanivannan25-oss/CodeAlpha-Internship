# Basic Chatbot - CodeAlpha Task 4

print("Chatbot: Hi! I'm your Chatbot. Type 'bye' to exit!")

while True:
    user = input("You: ").lower()

    if user == "bye":
        print("Chatbot: Bye! Nice talking to you!")
        break
    elif "hi" in user or "hello" in user or "hey" in user:
        print("Chatbot: Hello! How are you?")
    elif "how are you" in user:
        print("Chatbot: I'm good! How about you?")
    elif "your name" in user:
        print("Chatbot: My name is CodeBot!")
    elif "python" in user:
        print("Chatbot: Python is a super easy and powerful language!")
    elif "help" in user:
        print("Chatbot: I can chat with you! Try hi, how are you, python")
    else:
        print("Chatbot: Sorry, I didn't understand. Try again!")
