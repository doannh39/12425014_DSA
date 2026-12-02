n = int(input("Nhap n: "))
a = [int(input(f"a[{i}] = ")) for i in range(n)]
m = int(input("Nhap m: "))
tat_ca = []
def tim(i, tong, dang_chon):
    if i == n:
        return
    tong_moi = tong + a[i]
    gio_moi = dang_chon + [a[i]]
    if tong_moi == m:
        tat_ca.append(gio_moi)
    else:
        tim(i + 1, tong_moi, gio_moi)
    tim(i + 1, tong, dang_chon)
tim(0, 0, [])
if not tat_ca:
    print("Khong co cach phan tich!")
else:
    ngan_nhat = min(tat_ca, key=len)
    print('Ket qua = ',ngan_nhat)