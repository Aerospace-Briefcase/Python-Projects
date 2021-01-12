def func(*details):
    
    if len(details) > 1:
        print(f"The name is {details[0]} and age is {details[1]}!\n")
    
    else:
        print(f"The name is {details[0]}!")
    
func("SJ")

