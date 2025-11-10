thang_31 = [1, 3, 5, 7, 8, 10, 12]
m = int(input("Nhap so thang (1-12): "))
if m in thang_31:
    print(f"Thang {m} co 31 ngay.")
elif m == 2:
    print("Thang 2 co 28 hoac 29 nagy.")
else:
    print(f"thang {m} co 30 ngay.")