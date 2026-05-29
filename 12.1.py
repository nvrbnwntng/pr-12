import json

with open('12.json', 'r', encoding='utf-8') as file:
    mas = json.load(file)

for itom in mas['products']:
    print(f"Название: {itom['name']}")
    print(f"Цена: {itom['price']}")
    print(f"Вес: {itom['weight']}")

    if itom['available']:
        print("В наличии")
    else:
        print("Нет в наличии!")

    print()
