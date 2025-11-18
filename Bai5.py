a = int(input("Nhap so nguyen duong"))
temp = a
rev = 0
while a > 0:
    dig = a % 10
    rev = rev*10+dig
    a //= 10

if rev == temp:
    print("chuoi doi xung")
else:
    print("chuoi khong doi xung")
