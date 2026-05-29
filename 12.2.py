import json

with open('12.json', 'r', encoding='utf-8') as file:
   mas = json.load(file)

print("Текущие товары:")
for itom in mas['products']:
    print(f"{itom['name']} - {itom['price']} руб. - {'В наличии' if itom['available'] else 'Нет'}")

print("\nДобавление нового товара:")
name = input("Название: ")
price = int(input("Цена: "))
weight = int(input("Вес: "))
available = input("В наличии (да/нет): ").lower() == "да"

mas['products'].append({"name": name, "price": price, "weight": weight, "available": available})
with open('products.json', 'w', encoding='utf-8') as f:
    json.dump(mas, f, ensure_ascii=False, indent=2)

print("\nОбновленный список:")
for p in mas['products']:
    print(f"Название: {p['name']}")
    print(f"Цена: {p['price']}")
    print(f"Вес: {p['weight']}")
    print("В наличии" if p['available'] else "Нет в наличии!")
    print()
