filename = input().strip()

with open(filename, encoding='utf-8') as file:
    data = file.read().strip()

balance = 0

for symbol in data:
    if symbol == '(':
        balance += 1
    elif symbol == ')':
        balance -= 1
        if balance < 0:
            break

print("Правильная" if balance == 0 else "Неправильная")