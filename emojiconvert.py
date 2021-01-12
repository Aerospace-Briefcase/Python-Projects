text = input(">")

textlist = text.split(" ")

Emojidict = {
            ":)": "😁",
            ":(": "🙁",
            ";(": "😭",
            ";)": "😉"
}

output = ""

for item in textlist:
    output += Emojidict.get(item, item) + " "


print(output)