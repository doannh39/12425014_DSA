def USCLN(a, b):
    if b == 0:
        return a
    else:
        return USCLN(b, a % b)
a = int(input("Nhap a: "))
b = int(input("Nhap b: "))
print(f"USCLN cua {a} va {b} = {USCLN(a, b)}")
u = USCLN(a, b)
if u == 0:
    BSCNN = 0
else:
    BSCNN = a * b // u
print(f"BSCNN cua {a} va {b} = {BSCNN}")