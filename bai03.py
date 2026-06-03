raw_data = " eMP-001; nguyen van a ;0987654321;sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT "
while True:
    print("\n-----Hệ thống quản lý nhân sự-----")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa dữ liệu và in báo cáo")
    print("3. Tìm kiếm nhân viên theo mã ID")
    print("4. Thoát chương trình")
    
    choice = input("Nhập lựa chọn của bạn: ")
    
    if choice == "1":
        print("Chuỗi dữ liệu gốc:", raw_data)
        
    elif choice == "2":
        parts = raw_data.split("|")
        for part in parts:
            fields = part.split(";")
            id = fields[0].strip().upper()
            name = fields[1].strip().title()
            Department = fields[3].strip().upper()
            phone = fields[2].strip().replace("-", "")
            
            if phone.isdigit():
                phone_display = "******" + phone[6:]
                print(phone_display)
            else:
                print("Invalid Format")  
                
            print(id)
            print(name)
            print(Department)
            print("---------------")
            
    elif choice == "3":
        search_id = input("Nhập ID cần tìm: ").strip().upper()
        parts = raw_data.split("|")
        found = False
        for part in parts:
            fields = part.split(";")
            id = fields[0].strip().upper()
            name = fields[1].strip().title()
            Department = fields[3].strip().upper()
            phone = fields[2].strip().replace("-", "")
            
            if id == search_id:
                if phone.isdigit():
                    phone = "******" + phone[6:]
                else:
                    phone = "Invalid Format"
                print("Đã tìm thấy nhân viên:")
                print(id, name, Department, phone)
                found = True
                break
                
        if not found:
            print("Không tìm thấy nhân viên")
            
    # LÀM NỐT CASE 4 TẠI ĐÂY
    elif choice == "4":
        print("Đã thoát chương trình. Hẹn gặp lại!")
        break 
    else:
        print("Lựa chọn không hợp lệ. Vui lòng nhập từ 1 đến 4!")