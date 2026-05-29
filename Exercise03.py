raw_data = " eMP-001; nguyen van a ;0987654321;sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT "

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ NHÂN SỰ =====")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa dữ liệu và in báo cáo")
    print("3. Tìm kiếm nhân viên theo mã ID")
    print("4. Thoát chương trình")

    choice = input("Nhập lựa chọn: ")

    if choice.isdigit():
        choice = int(choice)
    else:
        choice = 0

    match choice:
        case 1:
            print("\nDữ liệu gốc:")
            print(raw_data)

        case 2:
            print("\n{:<10} {:<20} {:<15} {:<10}".format(
                "ID", "Họ tên", "Số điện thoại", "Phòng ban"
            ))

            employees = raw_data.split("|")

            for employee in employees:
                parts = employee.split(";")

                employee_id = parts[0].strip().upper()
                full_name = parts[1].strip().title()
                phone = parts[2].strip().replace("-", "")
                department = parts[3].strip().upper()

                if phone.isdigit():
                    masked_phone = "******" + phone[-4:]
                else:
                    masked_phone = "Invalid Format"

                print("{:<10} {:<20} {:<15} {:<10}".format(
                    employee_id,
                    full_name,
                    masked_phone,
                    department
                ))

        case 3:
            search_id = input("Nhập mã nhân viên: ").strip().upper()

            employees = raw_data.split("|")
            check = False

            for employee in employees:
                parts = employee.split(";")

                employee_id = parts[0].strip().upper()
                full_name = parts[1].strip().title()
                phone = parts[2].strip().replace("-", "")
                department = parts[3].strip().upper()

                if phone.isdigit():
                    masked_phone = "******" + phone[-4:]
                else:
                    masked_phone = "Invalid Format"

                if search_id == employee_id:
                    print("\nTHÔNG TIN NHÂN VIÊN")
                    print("ID:", employee_id)
                    print("Họ tên:", full_name)
                    print("SĐT:", masked_phone)
                    print("Phòng ban:", department)
                    check = True

            if check == False:
                print("Không tìm thấy nhân viên")

        case 4:
            print("Thoát chương trình")
            break

        case _:
            print("Lựa chọn không hợp lệ!")