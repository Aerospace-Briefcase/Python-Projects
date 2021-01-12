def keyValues(**values):
    for key, value in values.items():
        print(f"{key} and {value}\n")
        
         
Marks = {
        "Mike":98,
        "John":34,
        "Mark":78,
        "Blade":89}


keyValues(**Marks)