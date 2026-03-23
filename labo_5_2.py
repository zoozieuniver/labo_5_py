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

print()
print("Original Matrix:")
for i in range(n):
    for j in range(n):
        print(matrix[i][j], end="\t")
    print()

#перевіка діагоналей
for i in range(n):
    for j in range(n):
        if i == j:
            matrix[i][j] **= 2 #основна
        if i + j == n - 1:
            matrix[i][j] = 0 #побічна

# Виведення результату
print("\nModified Matrix:")
for i in range(n):
    for j in range(n):
        print(matrix[i][j], end="\t")
    print()

