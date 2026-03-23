n = int(input("Введіть розмір матриці N: "))
matrix = []

#заповнення матриці
for i in range(n):
    row = []
    for j in range(n):
        print("Елемент[",i,"][",j,"]")
        number = int(input("Введіть значення елемента: "))
        row.append(number)
    matrix.append(row)
