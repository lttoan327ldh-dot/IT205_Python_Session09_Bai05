# Danh sách đơn hàng ban đầu
order_list = [
    "GE001 - PENDING",
    "GE002 - ASSIGNED",
    "GE003 - DELIVERING"
]

while True:
    print("\n===== HỆ THỐNG ĐIỀU PHỐI GRAB EXPRESS =====")
    print("1. Hiển thị danh sách đơn hàng")
    print("2. Gán tài xế cho đơn hàng")
    print("3. Cập nhật trạng thái giao hàng")
    print("4. Hủy đơn hàng")
    print("5. Thoát chương trình")

    choice = input("Nhập lựa chọn: ").strip()

    # Hiển thị danh sách
    if choice == "1":

        if len(order_list) == 0:
            print("Danh sách đơn hàng hiện đang trống.")
        else:
            print("Danh sách đơn hàng hiện tại:")

            for index, order in enumerate(order_list, start=1):
                print(f"{index}. {order}")

    # Gán tài xế
    elif choice == "2":

        order_code = input(
            "Nhập mã đơn hàng cần gán tài xế: "
        ).strip().upper()

        found = False

        for i in range(len(order_list)):

            parts = order_list[i].split(" - ")

            code = parts[0]
            status = parts[1]

            if code == order_code:

                found = True

                if status == "PENDING":

                    order_list[i] = f"{code} - ASSIGNED"

                    print("Đơn hàng đã được gán tài xế.")

                else:
                    print(
                        "Chỉ có thể gán tài xế cho đơn hàng đang chờ xử lý."
                    )

                break

        if not found:
            print("Không tìm thấy mã đơn hàng.")

    # Cập nhật trạng thái
    elif choice == "3":

        order_code = input(
            "Nhập mã đơn hàng cần cập nhật: "
        ).strip().upper()

        found = False

        for i in range(len(order_list)):

            parts = order_list[i].split(" - ")

            code = parts[0]
            status = parts[1]

            if code == order_code:

                found = True

                if status == "ASSIGNED":

                    order_list[i] = f"{code} - DELIVERING"

                    print("Đơn hàng chuyển sang DELIVERING.")

                elif status == "DELIVERING":

                    order_list[i] = f"{code} - COMPLETED"

                    print("Đơn hàng đã COMPLETED.")

                elif status == "PENDING":

                    print(
                        "Đơn hàng chưa được gán tài xế, không thể chuyển sang trạng thái giao hàng."
                    )

                elif status == "COMPLETED":

                    print(
                        "Đơn hàng đã hoàn tất, không thể cập nhật tiếp."
                    )

                elif status == "CANCELLED":

                    print(
                        "Đơn hàng đã bị hủy, không thể cập nhật."
                    )

                break

        if not found:
            print("Không tìm thấy mã đơn hàng.")

    # Hủy đơn hàng
    elif choice == "4":

        order_code = input(
            "Nhập mã đơn hàng cần hủy: "
        ).strip().upper()

        found = False

        for i in range(len(order_list)):

            parts = order_list[i].split(" - ")

            code = parts[0]
            status = parts[1]

            if code == order_code:

                found = True

                if status == "PENDING" or status == "ASSIGNED":

                    order_list[i] = f"{code} - CANCELLED"

                    print("Đơn hàng đã được hủy.")

                elif status == "DELIVERING":

                    print(
                        "Đơn hàng đang được giao, không thể hủy."
                    )

                elif status == "COMPLETED":

                    print(
                        "Đơn hàng đã hoàn tất, không thể hủy."
                    )

                elif status == "CANCELLED":

                    print(
                        "Đơn hàng đã được hủy trước đó."
                    )

                break

        if not found:
            print("Không tìm thấy mã đơn hàng.")

    # Thoát chương trình
    elif choice == "5":

        print("Thoát chương trình")
        break

    # Nhập menu sai
    else:

        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")