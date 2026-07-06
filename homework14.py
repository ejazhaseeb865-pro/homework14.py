# Enhanced AI Chatbot

print("🤖 Hello! I am your AI Chatbot")

while True:

    # Ask user name
    name = input("What is your name? ")
    print("Hello", name + "!")

    # Ask user mood
    mood = input("How are you feeling today? (happy/sad/excited) ").lower()

    # Emotion-based responses
    if mood == "happy":
        print("That's great to hear! 😊")
    elif mood == "sad":
        print("I hope your day gets better soon 💙")
    elif mood == "excited":
        print("Awesome! Keep the energy high 😃")
    else:
        print("Thanks for sharing your feelings!")

    # Conversation topics
    topic = input("What would you like to talk about? (music/games/study) ").lower()

    if topic == "music":
        print("Music is fun! What's your favorite song?")
    elif topic == "games":
        print("Games are awesome! Which game do you play most?")
    elif topic == "study":
        print("Studying helps you learn new things every day!")
    else:
        print("That sounds interesting!")

    # Repeat or end chat
    again = input("Do you want to continue chatting? (yes/no) ").lower()

    if again == "no":
        print("Goodbye", name + "! Have a nice day 👋")
        break

    print("-----------------------------------") 
    