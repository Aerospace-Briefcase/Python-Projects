def is_even(number):
    c = number % 2
    even = False
    if c == 0:
        even = True
    else:
        even = False
    return even

print(is_even(3))

#