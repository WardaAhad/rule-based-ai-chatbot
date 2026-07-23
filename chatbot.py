print("===================================")
print(" Welcome to Rule-Based AI Chatbot ")
print("===================================")

while True:

    user = input("You: ").strip().lower()

    if user == "hello":
        print("Bot: Hi! Nice to meet you.")

    elif user == "how are you":
        print("Bot: I am fine. Thank you for asking.")

    elif user == "how is your day going":
        print("Bot: My day is going well. I hope your day is also going well.")

    elif user == "what is your name":
        print("Bot: My name is AI Chatbot.")

    elif user == "what are you doing right now":
        print("Bot: I am talking with you.")

    elif user == "tell me about yourself":
        print("Bot: I am a simple AI chatbot. I can answer your basic questions.")

    elif user == "tell me about the weather condition":
        print("Bot: The weather is sunny and pleasant today.")

    elif user == "thank you":
        print("Bot: You're welcome!")

    elif user == "bye":
        print("Bot: Goodbye! Have a nice day.")
        break

    else:
        print("Bot: Sorry, I don't understand your question.")