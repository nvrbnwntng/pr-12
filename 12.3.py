ru_en = {}

with open('en-ru.txt', 'r', encoding='utf-8') as file:
    for i in file:
        i = i.strip()
        if i:
            if ' - ' in i:
                eng, rus = i.split(' - ', 1)
            else:
                continue

            russian_parts = rus.split(',')

            for j in russian_parts:
                j = j.strip()

                if j not in ru_en:
                    ru_en[j] = []
                if eng not in ru_en[j]:
                    ru_en[j].append(eng)

sort = sorted(ru_en.keys())

with open('ru-en.txt', 'w', encoding='utf-8') as file:
    for word in sort:
        variants = sorted(ru_en[word])
        file.write(f"{word} – {', '.join(variants)}\n")
print('файл ru-en готов')
