n = int(input("Введите положительное пятизначное число: "))

first_part = n // 1000
last_part = n % 100

result = first_part * 100 + last_part

print(result)