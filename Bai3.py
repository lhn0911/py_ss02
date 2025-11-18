a = int(input("Nhap mot so nguyen: "))
if a % 3 == 0 and a % 5 == 0:
    print("so vua nhap chia het cho ca 3 va 5")
elif a % 3 == 0:
    print("so vua nhap chia het cho 3")
elif a % 5 == 0:
    print("so vua nhap chia het cho 5")
else:
    print("Nhap so nguyen")
