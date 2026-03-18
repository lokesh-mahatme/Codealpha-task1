def get_response(message):

    message = message.strip().lower()

    

    if message == "hello":

        return "Hi!"

    elif message == "how are you":

        return "I'm fine, thanks!"

    elif message == "bye":

        return "Goodbye!"

    else:

        return "I don't understand that."





def main():

    print("Welcome to the Basic Rule-Based Chatbot!")

    print("You can say: hello, how are you, or bye")

    print("-" * 40)

    

    while True:

        message = input("You: ").strip()

        

        bot_reply = get_response(message)

        

        print(f"Bot: {bot_reply}")

        

        if message.lower() == "bye":

            break





if __name__ == "__main__":

    main()
