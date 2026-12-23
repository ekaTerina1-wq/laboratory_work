def start_main():
    data = ["Команда ракет","Команда роботов"]
    while True:
        print("Старт:", data)
        print("1 - Добавить данные")
        print("2 - Удалить данные")
        print("3 - Найти данные")
        while True:
            try:
              command = int(input("Введите команду: "))
              break
            except ValueError:
                print("Введите число")
        if command == 1:
            name = input("Введите название: ")
            while name.casefold() in [item.casefold() for item in data] or len(name.replace(" ", "")) < 3:
                if name.casefold() in [item.casefold() for item in data]:
                    print("Название уже существует")
                else:
                    print("Название должно состоять минимум из 1 слова")
                name = input("Введите другое название: ")
            data.append(name)
            print("Результат:", data)
        if command == 2:
           name = input("Введите название: ")
           for item in data:
               if item.casefold() == name.casefold():
                 data.remove(item)
                 print("Результат:", data)
                 break
           else:
                 print("Такого названия нет")
        if command == 3:
           code = input("Введите код: ").upper()
           result = []
           for name in data:
               words = name.split()
               name_code = ""
               for word in words:
                name_code += word[0].upper()
               if name_code == code:
                   result.append(name)
           print("Результат:", result)
start_main()
