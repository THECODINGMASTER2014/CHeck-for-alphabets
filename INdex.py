text = input("Enter text: ")

has_alphabet = False

for char in text:
    if char.isalpha():
        has_alphabet = True
        break

if has_alphabet:
    print("The text contains an alphabet.")
else:
    print("The text does not contain any alphabet.")