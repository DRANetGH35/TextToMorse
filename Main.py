import json


while True:
    message = input("Enter a message with only A-Z, 0-9 .,?!-/@()")

    with open("morse-code.json", "r") as file:
        data = json.load(file)
        for char in message:
            if char in data:


