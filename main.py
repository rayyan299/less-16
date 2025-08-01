# First, let's create a file with some text in it
file = open("demo.txt", "w")
file.write("Line 1: Hello World!\nLine 2: Welcome to file handling.\nLine 3: Python is fun!")
file.close()

# 1. Read the whole file using read()
print("👉 Reading full content using read():")
file = open("demo.txt", "r")
print(file.read())
file.close()

# 2. Read line by line using readline()
print("\n👉 Reading line by line using readline():")
file = open("demo.txt", "r")
print(file.readline())
print(file.readline())
file.close()

# 3. Read all lines into a list using readlines()
print("\n👉 Reading all lines using readlines():")
file = open("demo.txt", "r")
lines = file.readlines()
print(lines)
file.close()

# 4. Looping through file lines directly
print("\n👉 Reading using loop:")
file = open("demo.txt", "r")
for line in file:
    print(line.strip())
file.close()
