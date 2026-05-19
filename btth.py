
# thông tin nhân viên 

status = 'y'
while status != 'n':
    
    soluong = int(input("Nhập số lượng nhân viên: "))
    print("")
    
    for i in range(1, soluong + 1):
        print(f"Nhân viên {i}")
        name_user = input("Tên nhân viên: ")
        day_user = int(input("Số ngày đi làm: "))
        
        print("Thông tin nhân viên:")
        print(f"Tên: {name_user}")
        print(f"Số ngày đi làm: {day_user}")
        
        if day_user >= 20:
            print("Nhân viên chuyên cần tốt")
        else:
            print("Cần cải thiện chuyên cần")
        print("")
        
    status = input("Tiếp tục chương trình? (y/n): ")
    print("")

print("chương trình kết thúc")