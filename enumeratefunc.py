list1 = ["John", "Mike", "Mark", "Victor"]

# for pos, item in enumerate(list1):
#     print(f"{pos} -- {item}")


# 2nd example

l1 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13]

for pos, num in enumerate(l1):
    if pos != 0 and pos % 2 == 0:
        print(f"{pos} -- {num}")
