# Дані користувачів та їхні оцінки
users = {
    "misha": {"password": "1234", "grades": [10, 8, 12, 4, 9]},
    "roma": {"password": "1111", "grades": [5, 7, 3, 10, 11]},
    "matviy": {"password": "2222", "grades": [4, 3, 8, 6, 9]},
    "pavlik": {"password": "3333", "grades": [12, 11, 10, 9, 8]}
}

# Введення логіна та пароля
login = input("Введіть логін: ")
password = input("Введіть пароль: ")

# Перевірка користувача
if login in users and users[login]["password"] == password:

    grades = users[login]["grades"]

    print("\nВаші оцінки:", grades)

    good = 0
    bad = 0

    for grade in grades:
        if grade >= 5:
            good += 1
        else:
            bad += 1

    print("Задовільних оцінок:", good)
    print("Незадовільних оцінок:", bad)

else:
    print("Неправильний логін або пароль!")
