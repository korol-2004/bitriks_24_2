# # 
# # Создаем произвольный словарь
# my_dict = {}

# # a) Добавляем новый элемент с ключом типа str и значением типа int
# my_dict['key_str'] = 42

# # b) Добавляем новый элемент с ключом типа кортеж (tuple) и значением типа список (list)
# my_dict[('key', 'tuple')] = [1, 2, 3]

# # c) Получаем элемент по ключу
# def get_element(dictionary, key):
#     return dictionary.get(key, 'Ключ не найден')

# # d) Удаляем элемент по ключу
# def delete_element(dictionary, key):
#     if key in dictionary:
#         del dictionary[key]
#     else:
#         print('Ключ не найден')

# # e) Получаем список ключей словаря
# def get_keys(dictionary):
#     return list(dictionary.keys())

# # Тестирование функций

# # Добавляем элементы в словарь
# print(f"Изначальный словарь: {my_dict}")

# # Получаем элемент
# key_to_get = 'key_str'
# print(f"Элемент по ключу '{key_to_get}': {get_element(my_dict, key_to_get)}")

# # Удаляем элемент
# key_to_delete = ('key', 'tuple')
# delete_element(my_dict, key_to_delete)
# print(f"Словарь после удаления элемента с ключом '{key_to_delete}': {my_dict}")

# # Получаем список ключей
# print(f"Список ключей словаря: {get_keys(my_dict)}")


import csv

# Создаем файл с данными о студентах
students_data = [
    ['Смоляга Ю.А.', '3Ит-12', '1', ' ', '1', ' ', '1', 8.9],
    ['Лапцевич Н.В.', '3Ит-12', ' ', '1', '1', '1', ' ', 6.9],
    ['Ковалёв Д.А.', '3Ит-12', ' ', ' ', '1', ' ', ' ', 5.7],
]

# Запись данных в CSV файл
filename = 'students.csv'
with open(filename, 'w', newline='', encoding='utf-8') as file:
    writer = csv.writer(file)
    writer.writerow(['Фамилия', 'Группа', 'Философия', 'Тестирование', 'Физ-ра', 'Базы данных', 'Высшая математика', 'Средний балл'])
    writer.writerows(students_data)

# Функция для чтения данных из CSV файла
def read_students_data(filename):
    students = []
    with open(filename, 'r', newline='', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        for row in reader:
            students.append(row)
    return students

# Функция для получения списка студентов, желающих слушать дисциплину X
def get_students_for_discipline(students, discipline_name):
    selected_students = [student for student in students if student[discipline_name] == '1']
    
    # Если число желающих превышает 8 человек, сортируем по среднему баллу и отбираем лучших
    if len(selected_students) > 8:
        selected_students.sort(key=lambda student: float(student['Средний балл']), reverse=True)
        selected_students = selected_students[:8]
    
    return selected_students

# Чтение данных о студентах из файла
students = read_students_data(filename)

# Ввод названия дисциплины с консоли
discipline_name = input("Введите название дисциплины: ")

# Получение списка студентов, желающих слушать указанную дисциплину
selected_students = get_students_for_discipline(students, discipline_name)

# Печать списка студентов
print(f"Студенты, желающие слушать дисциплину {discipline_name}:")
for student in selected_students:
    print(f"{student['Фамилия']} (Группа {student['Группа']}) - Средний балл: {student['Средний балл']}")
