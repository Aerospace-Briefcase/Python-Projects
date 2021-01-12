string = input("Enter name: ")

temp_variable = ""
i = 0

while i < len(string):
    if string[i] not in temp_variable:   
        temp_variable += string[i]
        
        print(f"{string[i]} : {string.count(string[i])}")
    
    
    i += 1
    
    
