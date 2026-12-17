from decorator import check_number

@check_number
def calculate(a, b):
    return a + b


a = int(input("Введіть перше число: "))
b = int(input("Введіть друге число: "))

result = calculate(a, b)

print("Результат:", result)