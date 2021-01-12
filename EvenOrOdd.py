lst = []

not_done = True

while not_done:
    user_input = input('Enter value: ')
    
    if user_input.lower() == 'done':
        not_done = False
    else:
        lst.append(int(user_input))
    
    

def even_or_odd(a_list):
    count_of_even = 0
    count_of_odd = 0
    for i in a_list:
        if i % 2 == 0:
            count_of_even += 1
        else:
            count_of_odd += 1
    print('Evens =',count_of_even,'Odds =',count_of_odd)


even_or_odd(lst)
            

