choice = True
while choice:
    employee_num = int(input("Nhap vao so luong nhan vien: "))
    for i in range(employee_num):
        print(f"Nhan vien {i + 1}")
        full_name = input("Nhap ho va ten: ")
        work_date = int(input("Nhap so ngay di lam: "))
        print("Thong tin nhan vien:")
        print(f"Ten: {full_name}")
        print(f"So ngay di lam: {work_date}")
        if work_date > 20:
            print("Nhan vien chuyen can tot")
        else:
            print("Can cai thien chuyen can")
    confirm = input("Ban co muon tiep tuc? (y/n): ")
    if confirm == "n":
        choice = False
        print("Da thoat chuong trinh!")
    elif confirm != "y":
        print("Lua chon khong hop le")
        choice = False