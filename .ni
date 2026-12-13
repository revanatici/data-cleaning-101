orders = [
    {"user": "  ali ", "amount": "150"},
    {"user": "AYSE", "amount": None},
    {"user": "mehmet", "amount": "-20"},
    {"user": "can", "amount": "yirmi"},
    {"user": "  zeynep ", "amount": "300"},
]

clean_orders = []
skipped = 0

for order in orders:
    amount = order["amount"]

    if amount is None:
        skipped += 1
        continue

    try:
        amount = int(amount)
    except ValueError:
        skipped += 1
        continue

    if amount <= 0:
        skipped += 1
        continue

    user = order["user"].strip().capitalize()
    clean_orders.append({"user": user, "amount": amount})

print("Temiz siparişler:", clean_orders)
print("Atlanan bozuk kayıt sayısı:", skipped)