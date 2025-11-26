def generate_ngrams(text, n):
    text = text.replace(" ", "")  
    return [text[i:i+n] for i in range(len(text) - n + 1)]

drug_names = [
    "Эспа-Бастин",
    "Итраконазол",
    "Нозефрин спрей назальный",
    "Левоцетиризин-Вертекс",
    "Аллергостин"
]

n = 3  

for name in drug_names:
    ngrams = generate_ngrams(name, n)
    print(f"Drug name: {name}")
    print(f"{n}-grams: {ngrams}")
    print()
