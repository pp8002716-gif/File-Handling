# 1. Count Number of Lines

with open("sample.txt", "r") as file:
    lines = file.readlines()

print("Number of lines:", len(lines))


# 2. Count Number of words
with open("sample.txt", "r") as file:
    data = file.read()

words = data.split()

print("Number of words:", len(words))


# 3. Count Characters
with open("sample.txt", "r") as file:
    data = file.read()

print("Number of characters:", len(data))


# 4. Copy File Content
with open("sample.txt", "r") as source:
    data = source.read()

with open("copy.txt", "w") as destination:
    destination.write(data)

print("File copied successfully")


# 5. Search a Word
word = input("Enter word to search: ")

with open("sample.txt", "r") as file:
    data = file.read()

if word in data:
    print("Word found")
else:
    print("Word not found")