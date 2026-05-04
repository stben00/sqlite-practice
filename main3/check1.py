


from operations1 import add,sub,mul,div
operations = {
    1: add,
    2: sub,
    3: mul,
    4: div,
}

symbols = {
    1:"+",
    2:"-",
    3:"*",
    4:"/",
}

def save_history(text):
    file = open("history.txt", "a", encoding="UTF-8")
    file.write(text + "\n")
    file.close()

def show_history():
    try:
        file = open("history.txt", "r", encoding="UTF-8")
        content = file.read()
        file.close()

        if content == "":
            print("История Пустая ")
        else:
            print("\n====== ИТОРИЯ ====== ")
            print(content)
    except FileNotFoundError:
        print("История пока не создана ")


while True:
    print("\n===== КАЛЬКУЛЯТОР =======")
    print("1. Сложение")
    print("2. Вычитание")
    print("3. Умножение")
    print("4. Деление")
    print("0.  Выход")
    print("5. История показать историю ")
    try:

        choice = int(input("Выберите операцию: "))
    except ValueError:
        print("номер операции: ")
        continue

    if choice == 0:
        print("Программа Закрываеться ")
        break

    if choice not in operations:
        print("Не верный выбор!")
        continue
    if choice == 5:
        print(show_history())


    if choice in operations:

        try:
            a = float(input("Введите первое число: "))
            b = float(input("Введите второе число: "))
        except ValueError:
            print("Ведите число только!")
            continue

        result = operations [choice](a,b)
        print("Результат: ", result)

        history_text = f"{a}  {symbols[choice]}  {b} = {result}"
        save_history(history_text)

