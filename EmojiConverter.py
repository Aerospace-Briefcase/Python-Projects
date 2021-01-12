name = input("Enter sentence: ").split(" ")

emojis = {
           ':)' : '😊',
           ':(' : '😒',

         }

new_sent = ""
for i in range(len(name)):

    if i == emojis.get(i):
        new_sent = emojis.get(i)
    else:
        new_sent += ' ' + name[i]

    


print(new_sent)


