#8.1
text = "Вивчати програмування на Python дуже цікаво"
words = text.split()
for index, word in enumerate(words, start=1):
    print(f"{index}: {word}")
#8.2
items = ["яблуко", "banana", "яблуко", "апельсин", "банан", "груша"]
unique_items = []
first_indices = []
seen = set()
for index, item in enumerate(items):
    if item not in seen:
        seen.add(item)
        unique_items.append(item)
        first_indices.append(index)
print("Унікальні елементи:", unique_items)
print("Індекси перших входжень:", first_indices)
for item, idx in zip(unique_items, first_indices):
    print(f"Елемент '{item}' вперше зустрічається під індексом {idx}")
#8.3
continents = ["Північна Америка", "Південна Америка"]
eastern_continents = ["Євразія", "Африка", "Австралія", "Антарктида"]
continents.extend(eastern_continents)
continents.extend(eastern_continents)
continents.sort()
print("Материки за алфавітом:")
for continent in continents:
    print("-", continent)