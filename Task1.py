# Task 1: Rule-Based Chatbot

def chatbot_response(user_input):
    user_input = user_input.lower()

    # Greeting responses
    if "hello" in user_input or "hi" in user_input:
        return "Hello! How can I help you today?"

    # Asking about well-being
    elif "how are you" in user_input:
        return "I'm just a program, but I'm doing great! How about you?"

    # Asking about name
    elif "your name" in user_input:
        return "I am a simple rule-based chatbot."

    # Goodbye
    elif "bye" in user_input or "exit" in user_input:
        return "Goodbye! Have a great day."

    # Default response
    else:
        return "I'm not sure how to respond to that."

# Chat loop
print("Chatbot: Hello! Type 'bye' to exit.")
while True:
    user_input = input("You: ")
    response = chatbot_response(user_input)
    print("Chatbot:", response)
    if "bye" in user_input.lower() or "exit" in user_input.lower():
        break
