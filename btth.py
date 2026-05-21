total_employees = int(input("Nhập số lượng nhân viên: "))

for i in range(1, total_employees + 1):
    print()
    
    employee_name = input("Nhập tên nhân viên: ").strip().title()
    work_days = int(input("Nhập số ngày làm: "))
    
    if work_days < 0 or work_days > 22:
        print("Dữ liệu không hợp lệ")
        continue
    
    if work_days == 0:
        print("Nhân viên nghỉ toàn bộ tháng")
        continue

    print(f"{employee_name}: ", end="")
    
    for star in range(work_days):
        print("*", end="")
    print()
    
    if work_days >= 18:
        print("Làm việc chăm chỉ")
    elif work_days < 10:
        print("Làm việc ít")
    else:
        print("Làm việc bình thường")