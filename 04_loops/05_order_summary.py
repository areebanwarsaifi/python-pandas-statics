names = ["Ronaldinho", "Messi", "Lamine Yamal", "Neymar"]
bills = [50, 70, 100, 55]

for name, amount in zip(names, bills):
    print(f"{name} paid {amount} dollars")