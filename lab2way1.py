def start_main(data, commands):
    answers = []
    for command in commands:
        choice = command[0]
        name = command[1]
        if choice == "add":
            if name in data:
                answers.append(False)
            else:
                data.append(name)
                answers.append(True)
        elif choice == "del":
            if name in data:
                data.remove(name)
                answers.append(True)
            else:
                answers.append(False)
        elif choice == "find":
            result = []
            search_code = name.upper()
            for item in data:
                words = item.split()
                code = ""
                for word in words:
                    code += word[0].upper()
                if code == search_code:
                    result.append(item)
            answers.append(result)
    return answers
commands_1 = [("find", "КР"), ("del", "Клуб роботов"), ("add", "Клуб роботов"), ("find", "РК")]
expect_1 = [["Клуб роботов", "Команда ракет"],True, True,["Команда ракет", "Клуб роботов"]]
actual_1 = start_main(["Клуб роботов", "Команда ракет"], commands_1)
print("Проверка 1:", expect_1 == actual_1)

commands_2 = [("add", "Клуб роботов"),("del", "Клуб роботов"),("find", "КР"),("find", "АБ")]
expect_2 = [True, False, ["Клуб роботов"],[]]
actual_2 = start_main([], commands_2)
print("Проверка 2:", expect_2 == actual_2)

commands_3 = [("add", "Клуб роботов"), ("add", "Команда ракет"), ("del", "Клуб роботов"), ("find", "КР")]
expect_3 = [True, True, True, ["Команда ракет"]]
actual_3 = start_main([], commands_3)
print("Проверка 3:", expect_3 == actual_3)
