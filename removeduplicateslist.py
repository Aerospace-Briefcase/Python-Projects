l1 = [45, 65, 34, 75, 64, 65, 75, 45, 34]

uniques = []

for item in l1:
    if item not in uniques:
        uniques.append(item)
    else:
        continue

print(uniques)