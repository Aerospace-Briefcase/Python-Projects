num = 1199997777467878899999292211737

for i in range(2, num):
    if num % i == 0:
        print('Not Prime')
        break
else:
    print('Prime')