def apply_shift(text, shift, language):
    if language.lower() in ["ru", "rus", "рус"]:
        lower_abc = "абвгдеёжзийклмнопрстуфхцчшщъыьэюя"
        upper_abc = "АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ"
    elif language.lower() in ["en", "eng", "англ"]:
        lower_abc = "abcdefghijklmnopqrstuvwxyz"
        upper_abc = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    else:
        return "ошибка: язык не поддерживается"

    result = ""
    
    for char in text:
        if char in lower_abc:
            alphabet = lower_abc
        elif char in upper_abc:
            alphabet = upper_abc
        else:
            result += char
            continue
        
        pos = alphabet.find(char)
        new_pos = (pos + shift) % len(alphabet)
        result += alphabet[new_pos]
    
    return result

# Ввод данных
file_path = input("Укажите файл: ")
shift_value = int(input("Величина сдвига: "))
lang_choice = input("Язык (ru/en): ")

# Чтение файла
try:
    with open(file_path, 'r', encoding='utf-8') as file:
        content = file.read()
except:
    print("Ошибка чтения файла")
    exit()

# Шифрование
processed_text = apply_shift(content, shift_value, lang_choice)

# Сохранение результата
with open("result.txt", 'w', encoding='utf-8') as file:
    file.write(processed_text)

print("Готово! Результат в result.txt")