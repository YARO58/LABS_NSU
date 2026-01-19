while True:
    try:
        s = input("Сколько строк вывести? ").strip()
        if not s:
            print("Введите число")
            continue
        
        n = int(s)
        if n < 1:
            print("Число должно быть больше 0")
            continue
        
        break
    except ValueError:
        print("Нужно ввести целое число")

строка = [1]

for номер in range(n):
    print(" ".join(str(x) for x in строка))
    
    if номер < n - 1:
        новая_строка = [1]
        
        for i in range(len(строка) - 1):
            новая_строка.append(строка[i] + строка[i + 1])
        
        новая_строка.append(1)
        строка = новая_строка