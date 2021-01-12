list1 = [3,2,6,1,7]
list2 = ['three','two','six','one']

zipped = list(zip(list1,list2))

print(zipped)

unzipped = list(zip(*zipped))

print(unzipped)

items = ['apple','banana','orange']
counts = [3,5,2]
prices = [33,21,19]


sentences = []

for (item,count,price) in zip(items,counts,prices):
    item,count,price = str(item),str(count),str(price)
    sentence = 'I bought '+ count +' ' + item +'s '+'at '+price
    sentences.append(sentence)
print(sentences)