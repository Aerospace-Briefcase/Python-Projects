string = input("Enter text: ").lower()

def is_palindrome(text):
    
    r_text = text[-1::-1]
    
    if text == r_text:
        return True
    
    return False



print(is_palindrome(string))

a = 5


    