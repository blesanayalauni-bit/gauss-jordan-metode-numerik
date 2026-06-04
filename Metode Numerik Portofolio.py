print("=== METODE GAUSS-JORDAN ===")

A = [
    [1.0, 1.0, 1.0, 150.0],
    [2.0, 1.0, 3.0, 290.0],
    [3.0, 2.0, 1.0, 310.0]
]

n = 3

for i in range(n):

    pivot = A[i][i]

    for j in range(n + 1):
        A[i][j] = A[i][j] / pivot

    for k in range(n):
        if k != i:
            faktor = A[k][i]

            for j in range(n + 1):
                A[k][j] = A[k][j] - faktor * A[i][j]

print("\nMatriks Hasil:")

for baris in A:
    print(baris)

x = A[0][3]
y = A[1][3]
z = A[2][3]

print("\n=== HASIL AKHIR ===")
print("x =", round(x, 2))
print("y =", round(y, 2))
print("z =", round(z, 2))