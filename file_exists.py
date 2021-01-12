def open_file(filename):
    try:
        with open(filename) as f:
            print(f.read())

    except:
        print(f"File '{filename}' does not exist!")


open_file("file11.txt")
open_file("file12.txt")
open_file("file13.txt")