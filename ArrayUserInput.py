import array

user_array = array.array('i',[])
count = True

while count:
    
    user = input('>')
    if user.lower() != 'done':
        
        user_array.append(int(user))
        search = input('Do you wanna search?')
        
        if search.lower() == 'yes':
            c = int(input('Element: '))
            actual_num = c + 1
            print(user_array.index(c))
            
        elif search.lower() == 'no':
            
            continue
        
        else:
            
            print('INVALID INPUT')
            continue
        
    else:
        
        count = False
        
    
print(user_array)
