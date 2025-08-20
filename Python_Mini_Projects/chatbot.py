def chatbot(user_input):
    responses = {
        "hi": "Hello! How are you?",
        "how are you": "I'm good, thanks for asking!",
        "bye": "Goodbye! Have a nice day!"
    }
    return responses.get(user_input.lower(), "Sorry, I don't understand.")

print("Chatbot: Hi, ask me something!")
while True:
    user = input("You: ")
    if user.lower() == "bye":
        print("Chatbot:", chatbot(user))
        break
    print("Chatbot:", chatbot(user))
