list1 = [11,52,11,11,24,11]

print(list1)
list1.insert(5,"H") # inserts an element at any index
print(list1)

list1.pop() # removes the last element
print(list1)

print(list1.index('H'))

list1.remove(11) # removes a particular element
print(list1)

# list1.clear()  # empties the list
# print(list1)

print(list1.index('H')) # gives the index of an element

print(list1.count(11))  # counts the number of elements

list1.pop(4)
print(list1)

list1.sort() # sorts the list
print(list1)
