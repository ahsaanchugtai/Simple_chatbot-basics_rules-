# Professional Rule-Based Chatbot

# =========================
# Response Database
# =========================
responses = {
    "greetings": {
        "hi": "Hello! How can I help you today?",
        "hello": "Hi there! Nice to meet you.",
        "hey": "Hey! What can I do for you?"
    },

    "questions": {
        "how are you": "I'm functioning perfectly!",
        "what is your name": "I am a rule-based chatbot.",
        "who created you": "I was created by Ahsaan Ahmed using Python.",
        "ok": "Great! Let me know if you have any other questions."
    },

    "farewell": {
        "bye": "Goodbye! Have a great day.",
        "exit": "Chat ended successfully.",
        "quit": "Closing chatbot. See you again!"
    },

    "default": "Sorry, I don't understand that command."
}

# =========================
# Chatbot Function
# =========================
def chatbot():
    print("===== Rule-Based Chatbot =====")
    print("Type 'exit' or 'bye' to stop.\n")

    while True:
        user_input = input("You: ").lower().strip()

        # Greeting Responses
        if user_input in responses["greetings"]:
            print("Bot:", responses["greetings"][user_input])

        # Question Responses
        elif user_input in responses["questions"]:
            print("Bot:", responses["questions"][user_input])

        # Exit Responses
        elif user_input in responses["farewell"]:
            print("Bot:", responses["farewell"][user_input])
            break

        # Unknown Input
        else:
            print("Bot:", responses["default"])


# =========================
# Program Execution
# =========================
chatbot()