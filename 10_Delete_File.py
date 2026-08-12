import os

if os.path.exists("sample.txt"):
    os.remove("sample.txt")
    print("File deleted successfully")
else:
    print("File does not exist")