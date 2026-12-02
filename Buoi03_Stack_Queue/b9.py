def phan_tich(con_lai, bat_dau, kq):
  if con_lai == 0:
    print(kq)
    return
  for i in range(bat_dau, con_lai + 1):
    phan_tich(con_lai - i, i, kq + [i])

n = int(input("Nhap so N: "))
if n <= 0:
  print("Vui long nhap N > 0!")
else:
  phan_tich(n, 1, [])