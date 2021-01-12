# count = 0
# list = [3,5,7,100,-15]
# 
# for i in list:
#     count = count + i
# print(count)

def sum_list(number):
    count = 0
    for i in number:
        count += i
    print(count)

sum_list([2,5,7])