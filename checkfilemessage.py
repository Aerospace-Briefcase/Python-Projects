def readFile(filename):
    try:
        with open(filename, "r") as f:
            print(f.read())
    except FileNotFoundError:
        print(f"The file named {filename} was not found!")


readFile("file11.txt")
readFile("file12.txt")
readFile("file13.txt")
   
    