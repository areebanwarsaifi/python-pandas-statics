chai_type = "Ginger chai"
customer_name = "Areeb"

print(f"Order for {customer_name}: {chai_type} please!")

chai_description = "Aromatic and Bold"
print(f"first word: {chai_description[:8]}")
print(f"first word: {chai_description[12:]}")
print(f"first word: {chai_description[::-1]}")

label_text = "Chai Spécial"
encoded_label = label_text.encode("utf-8")
print(f"non encoded label: {label_text}")
print(f"encoded label: {encoded_label}")
decoded_label = encoded_label.decode("utf-8")
print(f"decoded label: {decoded_label}")
