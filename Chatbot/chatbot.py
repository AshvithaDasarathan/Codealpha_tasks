def chatbot():
    print("🤖 Welcome to Simple Chatbot!")
    print("Type 'bye' to exit.\n")

    while True:
        user = input("You: ").lower().strip()

        if user in ["hello", "hi", "hey"]:
            print("Bot: Hello! Nice to meet you.")

        elif user == "how are you":
            print("Bot: I'm doing great. How about you?")

        elif user == "what is your name":
            print("Bot: I am a Python Chatbot.")

        elif user == "who created you":
            print("Bot: I was created by Ashvitha using Python.")

        elif user == "help":
            print("Bot: You can say hello, ask my name, or say bye.")

        elif user == "bye":
            print("Bot: Goodbye! Have a great day.")
            break

        else:
            print("Bot: Sorry, I don't understand that.")

chatbot()