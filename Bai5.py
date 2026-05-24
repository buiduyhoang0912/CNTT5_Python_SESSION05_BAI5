check = 0
while check != 3 :
    print(
    "==== MENU ====\n"
    "1. Nhập dữ liệu và xem báo cáo thống kê\n" 
    "2. Xem hướng dẫn sử dụng\n" 
    "3. Thoát chương trình\n"
)
    check = int(input("Nhập lựa chọn của bạn : "))
    match check : 
        case 1 :
            chinhanh = -1
            while chinhanh < 0 :
                chinhanh = int(input("Nhập số lượng chi nhánh : "))
                if chinhanh < 0 : 
                    print("Số chi nhánh không hợp lệ . Vui lòng nhập lại !")
            if chinhanh == 0 :
                print("Không có chi nhánh nào !")
            else : 
                b = ""
                danhsachlop = ""
                kiem = False
                chinnhanhmax = "Không có"
                max = -1
                for i in range(1,chinhanh+1) : 
                    print(f"Chi nhánh {i} : ")
                    lophoc = -1
                    while lophoc < 0 :
                        lophoc = int(input(f"Nhập số lượng lớp học chi nhánh {i}: "))
                        if lophoc < 0 : 
                            print("Lớp học của từng chi nhánh không hợp lệ . Vui lòng nhập lại !")
                    hocvien_count = 0
                    for j in range(1,lophoc + 1) :
                        hocvien = -1
                        while hocvien < 0 :
                            hocvien = int(input(f"Nhập số lượng sinh viên lớp {j} - Chi nhánh {i}: "))
                            if hocvien < 0 : 
                                print("Số học viên của 1 lớp không thể là số âm . Vui lòng nhập lại !")
                        hocvien_count += hocvien
                        if hocvien < 10 :
                            kiem = True
                            danhsachlop += (f"lớp {j} - chi nhánh {i} - {hocvien} học viên\n")
                    b += (f"\nTổng số sinh viên của chi nhánh {i} : {hocvien_count} ")
                    if hocvien_count > max :
                        max = hocvien_count
                        chinnhanhmax = f"Chi nhánh {i}"
            print("\n--- KẾT QUẢ ---")
            print(b)
            print(f"\nChi nhánh có tổng số học viên cao nhất : {chinnhanhmax}")
            if kiem == False : 
                print(f"\nKhông có lớp nào dưới 10 học viên")
            else :
                print(f"\nDanh sách các lớp có sĩ số dưới 10 học viên : \n{danhsachlop}")
        case 2 : 
            print("--- CHỨC NĂNG 2: HƯỚNG DẪN SỬ DỤNG ---")
            print("1. Cách nhập dữ liệu:")
            print("   - Bước 1: Nhập số lượng chi nhánh hiện có của Rikkei Education.")
            print("   - Bước 2: Với mỗi chi nhánh, nhập vào số lượng lớp học cụ thể.")
            print("   - Bước 3: Nhập số học viên cho từng lớp (Hệ thống sẽ không chấp nhận số âm).")
            print("2. Quy tắc thống kê tự động:")
            print("   - Hệ thống tự động tính tổng số học viên của từng chi nhánh ngay khi kết thúc nhập liệu lớp cuối.")
            print("   - Hệ thống so sánh để tìm ra chi nhánh đứng đầu về quy mô đào tạo.")
            print("   - Hệ thống tự động lọc và cảnh báo các lớp có nguy cơ sĩ số thấp (dưới 10 học viên).")
        case _:
            print("Lựa chọn không hợp lệ , vui lòng nhập lại ")
print("--- KẾT THÚC CHƯƠNG TRÌNH ---")
