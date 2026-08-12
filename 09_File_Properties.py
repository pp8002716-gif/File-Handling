file = open("sample.txt", "r")

print("File Name:", file.name)
print("File Mode:", file.mode)
print("File Closed:", file.closed)

file.close()

print("File Closed:", file.closed)