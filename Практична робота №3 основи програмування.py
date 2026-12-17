# Лабораторна робота №3

# Каталог товарів
products = {
    1: {"name": "Ноутбук", "price": 25000.00, "stock": 5},
    2: {"name": "Мишка", "price": 450.50, "stock": 10},
    3: {"name": "Клавіатура", "price": 1200.00, "stock": 7},
    4: {"name": "Навушники", "price": 850.99, "stock": 8}
}

cart = {}

# Форматування ціни
format_price = lambda price: f"{price:.2f} грн"


# Перегляд каталогу
def show_products():
    print("\n--- КАТАЛОГ ТОВАРІВ ---")
    for id, product in products.items():
        print(
            id, product["name"],
            format_price(product["price"]),
            "Залишок:", product["stock"]
        )


# Перегляд кошика
def show_cart():
    print("\n--- КОШИК ---")
    if not cart:
        print("Кошик порожній")
        return

    for id, quantity in cart.items():
        product = products[id]
        total = product["price"] * quantity
        print(
            product["name"], "Кількість:", quantity,
            "Сума:", format_price(total)
        )

    total_price = sum(
        products[id]["price"] * quantity
            for id, quantity in cart.items()
    )
    print("Загальна сума:", format_price(total_price))


# Додавання товару
def add_to_cart():
    show_products()
    id = int(input("Введіть номер товару: "))

    if id in products:
        quantity = int(input("Введіть кількість: "))

        if 0 < quantity <= products[id]["stock"]:
            cart[id] = cart.get(id, 0) + quantity
            print("Товар додано до кошика!")
        else:
            print("Недостатня кількість товару!")
    else:
        print("Такого товару немає!")


# Видалення товару
def remove_from_cart():
    show_cart()
    id = int(input("Введіть номер товару для видалення: "))

    if id in cart:
        del cart[id]
        print("Товар видалено!")
    else:
        print("Товар не знайдено в кошику!")


# Покупка товарів
def buy_products():
    if not cart:
        print("Кошик порожній!")
        return

    show_cart()
    confirm = input("Підтвердити покупку? (так/ні): ")

    if confirm.lower() == "так":
        for id, quantity in cart.items():
            products[id]["stock"] -= quantity

        cart.clear()
        print("Покупку успішно оформлено!")
    else:
        print("Покупку скасовано.")


# Вхід адміністратора
def admin():
    login = input("Логін адміністратора: ")
    password = input("Пароль адміністратора: ")

    if login == "admin" and password == "1234":
        print("\n--- ЗАЛИШКИ ТОВАРІВ ---")
        for product in products.values():
            print(
                product["name"], "-",
                product["stock"], "шт."
            )
    else:
        print("Неправильний логін або пароль!")


# Головне меню
while True:
    print("\n===== МІНІ МАГАЗИН =====")
    print("1. Переглянути каталог")
    print("2. Додати товар у кошик")
    print("3. Видалити товар з кошика")
    print("4. Переглянути кошик")
    print("5. Купити товари")
    print("6. Увійти як адміністратор")
    print("0. Вийти")

    choice = input("Ваш вибір: ")

    if choice == "1":
        show_products()
    elif choice == "2":
        add_to_cart()
    elif choice == "3":
        remove_from_cart()
    elif choice == "4":
        show_cart()
    elif choice == "5":
        buy_products()
    elif choice == "6":
        admin()
    elif choice == "0":
        print("Дякуємо за покупку!")
        break
    else:
        print("Неправильний вибір!")
