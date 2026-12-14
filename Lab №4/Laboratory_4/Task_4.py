words = ["Россия", "Путин", "Победа", "коллеги", "Путин", "все вместе"]

word_len = {}
for word in words:
    word_len[word] = len(word)

word_len_comp = {word: len(word) for word in words}

print("Обычный цикл:", word_len)
print("Dict comprehension:", word_len_comp)
