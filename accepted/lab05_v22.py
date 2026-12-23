#как находится айди:
#список: программа перебирает записи и проверяет item[0] == id.
#словарь: программа обращается по ключу book[id] или проверяет id in book.
#как сохраняется порядок добавления:
#список: сохраняет порядок автоматически в список по аппенд
#словарь: сохраняет порядок добавления ключей. Новая запись появляется в конце
book = [] #хранятся действующие записи
used_id = [] #хранятся все ID, которые когда-либо успешно добавлялись
def add(id, t, record):
    for old_id in used_id:
        if old_id == id:
            return False
    book.append([id, t, record])
    used_id.append(id)
    return True
def edit(id, t, record):
    for item in book:
        if item[0] == id:
            item[1] = t
            item[2] = record
            return True
    return False
def drop(id):
    for i in range(len(book)): #перебор записей в списке по индексу
        if book[i][0] == id: #
            del book[i]
            return True
    return False
print(add(1, 1, ('первый', ('A', 'X'))))
print(add(2, 2, ('первый', ('A', 'Y'))))
print(edit(1, 5, ('первый', ('B', 'X'))))
print(drop(2))
print(add(2, 3, ('второй', ('A', 'Y'))))
print(edit(10, 4, ('второй', ('A', 'X'))))
print(book)
print(used_id)


def report(book, L=None, R=None):  #репорт берёт записи из журнала бук , находит общие параметры двух команд для каждого объекта и возвращает готовый отчёт
    if L is not None and R is not None:
        if L >= R:
            return None
    records = [] #отдельный список,в котором будут только содержимые записей, подходящих для отчёта
    for item in book:
        if L is None or L <= item[1] < R:
            records.append(item[2])
    objects = [] #список объектов
    for record in records:
        object_code = record[1][0]
        if object_code not in objects:
            objects.append(object_code)
    objects.sort()
    result = []
    for object_code in objects:
        first = []
        second = [] #команды
        for record in records:
            if record[1][0] == object_code:  #проверяем, относится ли запись к текущему объекту
                if record[0] == 'первый':
                    if record[1][1] not in first:
                        first.append(record[1][1])
                if record[0] == 'второй':
                    if record[1][1] not in second:
                        second.append(record[1][1])
        same = [] #параметры, которые есть одновременно в первой и во второй команде
        for parameter in first:
            if parameter in second:
                same.append(parameter)
        same.sort()
        if len(same) > 0:
            result.append((object_code, same))
    return result



def check(L=None, R=None):  #ищет параметры, которые встречаются минимум у двух разных объектов в результате
    report_result = report(book, L, R)
    if report_result is None:
        return None
    parameters = []
    for item in report_result:
        for parameter in item[1]:
            if parameter not in parameters:
                parameters.append(parameter)
    result = []
    for parameter in parameters:
        count = 0
        for item in report_result:
            if parameter in item[1]:
                count += 1
        if count >= 2:
            result.append(parameter)
    result.sort()
    return result

book = []
used_id = []
# А. Простая готовая цепочка:
# добавляем две записи, затем смотрим репорт и чек
print(add(1, 1, ("первый", ("A", "X"))))
print(add(2,2,("второй",("A", "X"))))
print(report(book))
print(check())
#ожидается = [True,True,[("A", ["X"])],1]

book = []
used_id = []
# Б. Своя цепочка с эдит и дроп
# отчёт должен измениться после изменения и удаления записи
print(add(1,1,("первый", ("A", "X"))))
print(add(2,2,("второй",("A","X"))))
print(report(book))
print(edit(2,2,("второй", ("A","Y"))))
print(report(book))
print(drop(2))
print(report(book))
#ожидается = [True,True,[("A", ["X"])],True,[],True,[]]


book = []
used_id = []
# В. два отказа:
# повторный айди и эдит несуществующей записи
# после отказов отчёт не должен измениться
# далее проверяем, что следующая команда выполняется
print(add(1, 1, ("первый", ("A","X"))))
print(add(2, 2, ("второй", ("A", "X"))))
print(report(book))
print(add(1, 3, ("первый", ("B", "Y"))))
print(edit(99, 3, ("первый", ("B", "Y"))))
print(report(book))
print(add(3, 4, ("первый", ("B", "Z"))))
#ожидается = [True,True,[("A", ["X"])],False,False,[("A", ["X"])],True]


book = []
used_id = []
# Г. неверный период
# если L >= R, оба запроса должны вернуть нон
print(add(1, 1, ("первый", ("A", "X"))))
print(add(2, 2, ("второй", ("A", "X"))))
print(report(book,5, 2))
print(check(5, 2))
#ожидается = [True,True,None,None]
