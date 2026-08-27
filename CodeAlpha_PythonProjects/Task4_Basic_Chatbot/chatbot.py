def get_response(message):
    message = message.strip().lower()

    if message in ("hello", "hi", "hey"):
        return "Hi! Nice to meet you."
    elif message in ("how are you", "how are you?"):
        return "I'm fine, thanks!"
    elif message in ("bye", "goodbye", "exit"):
        return "Goodbye! Have a great day."
    elif "name" in message:
        return "I'm a simple Python rule-based chatbot."
    elif "help" in message:
        return "You can say hello, ask how I am, or say bye."
    else:
        return "Sorry, I don't understand that yet."

def main():
    print("=== Basic Python Chatbot ===")
    print("Type 'bye' to exit.")

    while True:
        user_input = input("\nYou: ")
        response = get_response(user_input)
        print("Bot:", response)

        if user_input.strip().lower() in ("bye", "goodbye", "exit"):
            break

if __name__ == "__main__":
    main()
