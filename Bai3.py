#Phân tích:
# Input:
# Dữ liệu người dùng nhập từ menu:
# Lựa chọn menu (1 → 4)
# Mã nhân viên cần tìm kiếm
# Output:
# - Hiển thị chuỗi dữ liệu gốc.
# - Báo cáo nhân sự đã chuẩn hóa
# - In ra phiếu thông tin nhân viên nếu tìm thấy 
# hoặc thông báo không tìm thấy nhân viên
# - In thông báo thoát chương trình

#Giải pháp:
# Bước 1: Tách danh sách nhân viên(dùng split())
# Bước 2: Tách thông tin từng nhân viên(dùng split())
# Bước 3: Chuẩn hóa dữ liệu(dùng strip() để loại bỏ các 
#         khoảng trắng và upper(), title(), replace())
# Bước 4: Tìm kiếm nhân viên
# Bước 5: Kiểm tra lỗi menu

# Pseudocode
# Bắt đầu chương trình
# Lặp vô hạn
#     Hiển thị menu
#     Nhập lựa chọn
#     Nếu nhập sai kiểu dữ liệu
#         Thông báo lỗi
#         Tiếp tục vòng lặp
#     Nếu lựa chọn = 1
#         In dữ liệu gốc
#     Nếu lựa chọn = 2
#         Tách nhân viên
#         Chuẩn hóa từng trường
#         In bảng báo cáo
#     Nếu lựa chọn = 3
#         Nhập mã nhân viên
#         Chuẩn hóa mã tìm kiếm
#         Duyệt danh sách nhân viên
#             Nếu tìm thấy
#                 In thông tin
#                 Đánh dấu đã tìm thấy
#         Nếu không tìm thấy
#             In thông báo
#     Nếu lựa chọn = 4
#         In "Thoát chương trình"
#         Kết thúc
#     Nếu lựa chọn khác 1-4
#         Thông báo lỗi
# Kết thúc

#Phần code:
for emp in employees:
        if emp["id"] == search_id:
            print("\n===== THÔNG TIN NHÂN VIÊN =====")
            print(f"ID: {emp['id']}")
            print(f"Họ tên: {emp['name']}")
            print(f"SĐT: {emp['phone']}")
            print(f"Phòng ban: {emp['department']}")

            found = True
            break

if not found:
    print("Không tìm thấy nhân viên")
    while True:

        print("\n===== HỆ THỐNG QUẢN LÝ NHÂN SỰ =====")
        print("1. Hiển thị chuỗi dữ liệu gốc")
        print("2. Chuẩn hóa dữ liệu và in báo cáo")
        print("3. Tìm kiếm nhân viên theo mã ID")
        print("4. Thoát chương trình")
        try:
            choice = int(input("Nhập lựa chọn: "))
            if choice == 1:
                show_raw_data()

            elif choice == 2:
                show_report()

            elif choice == 3:
                search_employee()

            elif choice == 4:
                print("Thoát chương trình")
                break
            else:
                print(
                    "Lựa chọn không hợp lệ, vui lòng nhập lại!"
                )
        except ValueError:
            print(
                "Lựa chọn không hợp lệ, vui lòng nhập lại!")