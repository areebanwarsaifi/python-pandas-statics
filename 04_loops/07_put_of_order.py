flavours = ["Ginger", "Out of stock", "Lemon", "Discontinued", "Tusli"]


for flavour in flavours:
    if flavour == "Out of Stock":
        continue
    if flavour == "Discontinued":
        print(f"{flavour} item found")
        break
    print(f"Discontinued item found")

print(f"Out side of loop")