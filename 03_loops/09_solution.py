items = ["apple", "banana", "orange", "apple", "mango"]
unique_items = ()

for item in items:
    for item in unique_items:
        print("duplicate:", item)
        break
    unique_items.add(item)
    