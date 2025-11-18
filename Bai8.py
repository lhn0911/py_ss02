a = int(input("Nhap canh thu nhat : "))
b = int(input("Nhap canh thu hai : "))
c = int(input("Nhap canh thu ba : "))
if a+b > c and b+c > a and a+c > b:
    print("3 canh la 3 canh cua tam giac")
else:
    print("3 canh khong phai 3 canh cua tam giac")
