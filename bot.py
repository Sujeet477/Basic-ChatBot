# Rule Based Python ChatBot

import datetime
import time

name = input("Welcome ! Enter Your Name :")
presentHour = datetime.datetime.now().hour

if 5 <= presentHour <= 11:
    print("Good Morning!!!", name)
elif 11 <= presentHour <= 17:
    print("Good Afternoon!!!", name)
elif 17 <= presentHour <= 20:
    print("Good Evening!!!", name)
else:
    print("Good Night!!!", name)


print("Heyyyyyyy!! Welcome to Your ChatBot")
print("You can ask me basic question, Type 'bye' to exit from the bot")

#ChatBot Memory Creation

responses = {
    "hello": "Hi, Welcome... How can I help you?",
    "how are you": "I am good. Thank you",
    "who are you": "I am a smart ChatBot!",
    "how can you help me": "I am able to answer your basic question",
    "happy": " Great, to hear that"
}

# Method/ Function to get response of ChatBot

def getResponseOfBot(userQuestion):
    userQuestion = userQuestion.lower()
    for eachKey in responses:
        if eachKey in userQuestion:
            return responses[eachKey]
        
    return "I am not able to tell that yet. I am still in learning mode now..."


#Take user Input

while True:
    userInput = input("Please! Ask your question?")
    reply = getResponseOfBot(userInput)
    print("Bot Response:", reply)

    if "bye" in userInput.lower():
        break