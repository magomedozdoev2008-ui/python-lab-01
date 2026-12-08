price_candy = float(input("Цена конфет за кг: "))
price_cookie = float(input("Цена печенья за кг: "))
price_apple = float(input("Цена яблок за кг: "))

x = float(input("Масса конфет (кг): "))
y = float(input("Масса печенья (кг): "))
z = float(input("Масса яблок (кг): "))

total = price_candy * x + price_cookie * y + price_apple * z
print(f"Общая стоимость: {total:.2f}")