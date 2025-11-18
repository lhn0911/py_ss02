a = int(input("Nhap so nguyen thu nhat : "))
b = int(input("Nhap so nguyen thu hai : "))
if a > b:
    a, b = b, a
for i in range(a, b+1):
    if i < 2:
        continue

    check = True
    for j in range(2, int(i**0.5)+1):
        if i % j == 0:
            check = False
            break
    if check:
        print(i)
