name = input("Enter the text: ").lower()
name_start = name.find("apple")

name_list = name[name_start:]
name2 = name_list.split(" ")

print(name2[0])