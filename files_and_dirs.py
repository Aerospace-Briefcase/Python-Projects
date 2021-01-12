from pathlib import Path

p1 = Path()

# print(p1.exists()) # checks if a path exists or not

# p1.rmdir() # remove a directory
# p1.mkdir() # create a directory

for files in p1.glob("*"):
    print(files)
