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

sum_main = 0
sum_sec = 0
is_symmetric = True

for i in range(n):
    for j in range(n):
        # Сума головної діагоналі
        if i == j:
            sum_main += matrix[i][j]
            
        # Сума побічної діагоналі
        if i + j == n - 1:
            sum_sec += matrix[i][j]
            
        # Перевірка на симетрію
        if matrix[i][j] != matrix[j][i]:
            is_symmetric = False

print("Сума основної діагоналі =", sum_main)
print("Сума побічної діагоналі =", sum_sec)
print("Симетричність =", is_symmetric)