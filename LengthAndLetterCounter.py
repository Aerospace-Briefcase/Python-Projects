name, letter = input("Enter your name and any character: ").split(",")

lower_name = name.lower()
lower_letter = letter.lower()
letter_with_no_space = lower_letter.strip()

length_of_name = len(lower_name.strip()) 
letters_encountered = lower_name.count(letter_with_no_space)

print(f"The length of your name is {length_of_name} characters and the number of{lower_letter.upper()} in your name is {letters_encountered}")