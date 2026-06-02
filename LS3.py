# Phân tích và Thiết kế Giải pháp
# Input
# Tên người gửi (string)
# Số điện thoại người gửi (string)
# Địa chỉ lấy hàng (string)
# Tên người nhận (string)
# Số điện thoại người nhận (string)
# Địa chỉ giao hàng (string)
# Mã đơn hàng (string)
# Ghi chú giao hàng (string)
# Từ khóa tìm kiếm và thay thế (string)

# Output
# Báo cáo thống kê đơn hàng (chuẩn hóa tên, địa chỉ, ghi chú…)
# Mã đơn hàng chuẩn hóa
# Số điện thoại đã được ẩn một phần
# Ghi chú sau khi tìm kiếm và thay thế từ khóa
# Thông báo thoát chương trình

# Giải pháp
# Sử dụng menu CLI với vòng lặp while True.
# Kiểm tra dữ liệu hợp lệ bằng strip(), isdigit(), len().
# Xử lý chuỗi với các phương thức:
# strip(), title(), lower(), upper(), split(), replace()

# Edge cases:
# Trường dữ liệu rỗng → báo lỗi
# Số điện thoại không hợp lệ (không phải số, không đủ 10 ký tự)
# Chưa nhập ghi chú nhưng chọn chức năng tìm kiếm
# Lựa chọn menu không hợp lệ hoặc không phải số

# Pseudocode
# while True:
#     in ra menu
#     nhập lựa chọn
    
#     nếu lựa chọn == 1:
#         nhập dữ liệu đơn hàng
#         kiểm tra hợp lệ
#         xử lý & in báo cáo
    
#     nếu lựa chọn == 2:
#         nhập mã đơn hàng
#         chuẩn hóa: strip, upper, thay khoảng trắng bằng '-', thêm GRAB- nếu chưa có
    
#     nếu lựa chọn == 3:
#         nhập số điện thoại người gửi và người nhận
#         kiểm tra hợp lệ (10 ký tự, chỉ số)
#         ẩn số điện thoại: giữ 3 số đầu, 2 số cuối, giữa thay bằng '*'
    
#     nếu lựa chọn == 4:
#         kiểm tra đã có ghi chú chưa
#         nhập từ khóa tìm, từ khóa thay thế
#         nếu có → thay thế, đếm số lần
#         nếu không → báo không tìm thấy
    
#     nếu lựa chọn == 5:
#         in "Thoát chương trình"
#         break
    
#     nếu lựa chọn không hợp lệ:
#         báo lỗi và yêu cầu nhập lại
import re

# Biến toàn cục để lưu ghi chú
ghi_chu = ""

while True:
    print("\n===== MENU =====")
    print("1. Nhập dữ liệu đơn hàng và xem báo cáo thống kê")
    print("2. Chuẩn hóa mã đơn hàng")
    print("3. Ẩn số điện thoại khách hàng")
    print("4. Tìm kiếm và thay thế từ khóa trong ghi chú giao hàng")
    print("5. Thoát chương trình")

    choice = input("Nhập lựa chọn (1-5): ")

    # Kiểm tra lựa chọn có phải số không
    if not choice.isdigit():
        print("Lựa chọn không hợp lệ, vui lòng nhập lại.")
        continue

    choice = int(choice)

    if choice == 1:
        sender_name = input("Nhập tên người gửi: ").strip()
        if not sender_name:
            print("Tên người gửi không được bỏ trống")
            continue

        sender_phone = input("Nhập số điện thoại người gửi: ").strip()
        if not sender_phone:
            print("Số điện thoại người gửi không được bỏ trống")
            continue

        pickup_address = input("Nhập địa chỉ lấy hàng: ").strip()
        if not pickup_address:
            print("Địa chỉ lấy hàng không được bỏ trống")
            continue

        receiver_name = input("Nhập tên người nhận: ").strip()
        if not receiver_name:
            print("Tên người nhận không được bỏ trống")
            continue

        receiver_phone = input("Nhập số điện thoại người nhận: ").strip()
        if not receiver_phone:
            print("Số điện thoại người nhận không được bỏ trống")
            continue

        delivery_address = input("Nhập địa chỉ giao hàng: ").strip()
        if not delivery_address:
            print("Địa chỉ giao hàng không được bỏ trống")
            continue

        ghi_chu = input("Nhập ghi chú giao hàng: ").strip()
        if not ghi_chu:
            print("Ghi chú giao hàng không được bỏ trống")
            continue

        print("\n--- Báo cáo thống kê ---")
        print("Tên người gửi:", sender_name.title())
        print("Tên người nhận:", receiver_name.title())
        print("Địa chỉ lấy hàng:", " ".join(pickup_address.split()))
        print("Địa chỉ giao hàng:", " ".join(delivery_address.split()))
        print("Ghi chú:", ghi_chu)
        print("Độ dài ghi chú:", len(ghi_chu))
        print("Số lượng từ trong ghi chú:", len(ghi_chu.split()))
        print("Ghi chú chữ thường:", ghi_chu.lower())
        print("Ghi chú chữ hoa:", ghi_chu.upper())

    elif choice == 2:
        order_code = input("Nhập mã đơn hàng: ").strip()
        if not order_code:
            print("Mã đơn hàng không được bỏ trống")
            continue
        normalized = order_code.upper().replace(" ", "-")
        if not normalized.startswith("GRAB-"):
            normalized = "GRAB-" + normalized
        print("Mã đơn hàng ban đầu:", order_code)
        print("Mã đơn hàng chuẩn hóa:", normalized)

    elif choice == 3:
        sender_phone = input("Nhập số điện thoại người gửi: ").strip()
        receiver_phone = input("Nhập số điện thoại người nhận: ").strip()

        def hide_phone(phone):
            if not phone.isdigit():
                return "Số điện thoại không hợp lệ: chỉ chứa chữ số"
            if len(phone) != 10:
                return "Số điện thoại không hợp lệ: phải có đúng 10 ký tự"
            return phone[:3] + "*****" + phone[-2:]

        print("SĐT người gửi:", hide_phone(sender_phone))
        print("SĐT người nhận:", hide_phone(receiver_phone))

    elif choice == 4:
        if not ghi_chu:
            print("Chưa có ghi chú giao hàng để tìm kiếm")
            continue

        keyword_find = input("Nhập từ khóa cần tìm: ")
        keyword_replace = input("Nhập từ khóa thay thế: ")

        count = ghi_chu.count(keyword_find)
        if count > 0:
            new_note = ghi_chu.replace(keyword_find, keyword_replace)
            print("Số lần xuất hiện của từ khóa:", count)
            print("Ghi chú sau khi thay thế:", new_note)
        else:
            print("Không tìm thấy từ khóa trong ghi chú")

    elif choice == 5:
        print("Thoát chương trình")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại.")
