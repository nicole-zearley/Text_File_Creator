name = input("What's your name? \n")
color = input("Whats's your favorie color? \n")
with open('example.txt', 'w') as file:
    file.write(f"{name} created this file")
    file.write(f"Their favorite color is {color}")

