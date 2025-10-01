import json


while True:
    i = 0
    message_valid = True
    message = input("Enter a message with only A-Z, 0-9 .,?!-/@()")
    morse = ""
    with open("morse-code.json", "r") as file:
        data = json.load(file)
        # Go through every character of the string,
        # checking it's valid before using its respective value in the json file.
        # (converts all letters to lowercase)
        while message_valid and i < len(message):
            for char in message:
                i += 1
                if char.lower() in data.keys():
                    morse = morse + data[char.lower()] + " "
                else:
                    message_valid = False
                    print(f'character: {char} not allowed')
        if message_valid:
            print(morse)
        else:
            print('message not valid')