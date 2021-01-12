def increment(num):
    try:
        return int(num) + 1

    except:
        raise TypeError("Value can't be converted to int!")



num = increment("five")
print(num)