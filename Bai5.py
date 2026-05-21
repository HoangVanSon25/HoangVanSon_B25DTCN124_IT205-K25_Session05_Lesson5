while True:
    print("\n" + "="*20 + " MENU CHƯƠNG TRÌNH " + "="*20)
    print("1. Nhập dữ liệu và xem báo cáo thống kê")
    print("2. Hiển thị hướng dẫn sử dụng")
    print("3. Thoát chương trình")
    print("="*59)
    
    menu_input = input("Chọn chức năng (1-3): ")

    if menu_input != "1" and menu_input != "2" and menu_input != "3":
        print("Lỗi! Lựa chọn không hợp lệ! Vui lòng chọn đúng số từ 1 đến 3.")
        continue  # Quay lại menu chính

    # CHỨC NĂNG 1
    if menu_input == "1":
        
        while True:
            branches_input = input("Nhập số lượng chi nhánh: ")
            if branches_input.isdigit():
                num_branches = int(branches_input)
                if num_branches > 0:
                    break
                else:
                    print("Lỗi! Số lượng chi nhánh phải lớn hơn 0. Vui lòng nhập lại.")
            else:
                print("Lỗi! Đầu vào không hợp lệ. Vui lòng nhập một số nguyên dương!")

        max_students = -1
        best_branch_id = 0
        low_classes_report = "" 

        for i in range(1, num_branches + 1):
            print(f"\n--- Nhập dữ liệu cho Chi nhánh {i} ---")
            
            while True:
                classes_input = input(f"Nhập số lượng lớp học của Chi nhánh {i}: ")
                if classes_input.isdigit():
                    num_classes = int(classes_input)
                    if num_classes > 0:
                        break
                    else:
                        print("Lỗi! Số lượng lớp học phải lớn hơn 0. Vui lòng nhập lại.")
                else:
                    print("Lỗi! Đầu vào không hợp lệ. Vui lòng nhập một số nguyên dương!")

            branch_total_students = 0

            for j in range(1, num_classes + 1):
                
                while True:
                    students_input = input(f"  + Nhập số học viên của lớp {j}: ")
                    if students_input.isdigit():
                        students_count = int(students_input)
                        break 
                    else:
                        print("  Lỗi! Sĩ số học viên không hợp lệ (không được âm hoặc chứa chữ). Nhập lại!")

                branch_total_students += students_count

                if students_count < 10:
                    low_classes_report += f"   - Chi nhánh {i} - Lớp {j} ({students_count} học viên)\n"

            print(f">> Kết quả Chi nhánh {i}: Tổng số học viên = {branch_total_students}")

            if branch_total_students > max_students:
                max_students = branch_total_students
                best_branch_id = i

        print("\n" + "*"*15 + " BÁO CÁO TỔNG HỢP TOÀN HỆ THỐNG " + "*"*15)
        print(f"1. Chi nhánh có tổng số học viên cao nhất: Chi nhánh {best_branch_id} ({max_students} học viên)")
        
        print("2. Danh sách các lớp có sĩ số dưới 10 học viên:")

        if low_classes_report == "":
            print("   -> Thông báo: Không có lớp nào dưới 10 học viên trên toàn hệ thống.")
        else:
            print(low_classes_report, end="")
        print("*"*62)

    # CHỨC NĂNG 2
    elif menu_input == "2":
        print("\n" + "-"*20 + " HƯỚNG DẪN SỬ DỤNG " + "-"*20)
        print("Bước 1: Chọn phím 1 tại MENU chính để bắt đầu chạy hệ thống thống kê.")
        print("Bước 2: Khai báo số lượng chi nhánh, số lớp và sĩ số học viên.")
        print("Quy tắc ràng buộc hệ thống:")
        print(" - Số lượng chi nhánh và số lượng lớp học bắt buộc phải lớn hơn 0.")
        print(" - Số học viên của mỗi lớp học phải là số nguyên dương hoặc bằng 0.")
        print(" - Hệ thống tự động lọc ra các lớp cảnh báo có dưới 10 học viên.")
        print("-"*59)

    # CHỨC NĂNG 3
    elif menu_input == "3":
        print("\nThoát chương trình thành công. Hẹn gặp lại!")
        break