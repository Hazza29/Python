from random import shuffle

characters = ["Jake", "Amy", "Rosa", "Terry", "Raymond", "Charles", "Gina", "Norm", "Michael", "Kevin"]

shuffle(characters)

output = ""

for i in range(0, len(characters)):
    if i == len(characters) - 1:
        output = f"{output} and {characters[i]}"
    elif i == len(characters) - 2:
        output = f"{output}{characters[i]}"
    else:
        output = f"{output}{characters[i]}, "

print(f"{output}.")
