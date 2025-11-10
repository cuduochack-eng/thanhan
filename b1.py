can = ["Canh", "Tan", "Nham", "Quy", "Giap", "At", "Binh", "Dinh", "Mau", "Ky"]
chi = ["Than", "Dau", "Tuat", "Hoi", "Ti", "Suu", "Dan", "Meo", "Thin", "Ty", "Ngo", "Mui"]
nam = int(input("Nhap nam duong lich"))
can_index = nam % 10
chi_index = nam % 12
print(f"Nam {nam} la nam {can[can_index]} {chi[chi_index]}")
