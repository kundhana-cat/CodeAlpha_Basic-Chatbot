def chatbot():
    responses = {
        "hello": "Hi there!",
        "hi": "Hello!",
        "how are you": "I'm fine, thanks!",
        "what is your name": "I'm a simple Python chatbot.",
        "bye": "Goodbye!",
        "goodbye": "See you later!"
    }

    print("Chatbot: Hello! Type 'bye' or 'goodbye' to exit.")

    while True:
        user_input = input("You: ").lower().strip()

        if user_input in ["bye", "goodbye"]:
            print("Chatbot:", responses[user_input])
            break

        reply = responses.get(user_input, "I don't understand.")
        print("Chatbot:", reply)

if __name__ == "__main__":
    chatbot()
