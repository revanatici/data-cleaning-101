import csv
import json

clean_orders = []
skipped = 0
total_amount = 0

with open("orders.csv", encoding="utf-8") as file:
    orders = csv.DictReader(file)
    # for döngün buradan (4 boşluk içeriden) devam edecek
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
        total_amount += amount


with open("clean_orders.json", "w" , encoding="utf-8") as json_file:
    json.dump(clean_orders, json_file , indent = 2 , ensure_ascii = False)


print("Toplam geçerli ciro:",total_amount)
print("Temiz siparişler:", clean_orders)
print("Atlanan bozuk kayıt sayısı:", skipped)