order_list = [
    "GE001 - PENDING",
    "GE002 - DELIVERING",
    "GE003 - CANCELLED"
]

while True:
    choice = int(input(f"""
===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====
1. Hiển thị danh sách đơn hàng
2. Cập nhật danh sách đơn hàng
3. Thống kê đơn hàng theo trạng thái
4. Thoát chương trình
==================================================
                       
Nhập lựa chọn của bạn (1-4): """))
    match choice:
        case 4:
            print("Thoát chương trình !!")
            break

        case 1:
            if len(order_list) > 0:
                print(f"""
Danh sách đơn hàng hiện tại:""")
                for i, product in enumerate(order_list):
                    print(f"""
{i + 1}. {product}
""")        
            else:
                print("Danh sách đơn hàng hiện đang trống")

        case 2:
            while True:
                choose = int(input(f"""
----- CẬP NHẬT DANH SÁCH ĐƠN HÀNG -----
1. Thêm đơn hàng mới
2. Sửa đơn hàng theo vị trí
3. Xóa đơn hàng theo vị trí
4. Quay lại menu chính
=======================================
                                
Nhập lựa chọn của bạn (1-4): """))
                match choose:
                    case 4:
                        print("Quay lại Menu chính !!")
                        break
                    case 1:
                        id_product = input("Nhập mã đơn hàng: ").strip().upper()
                        status_product = input("Nhập trạng thái đơn hàng: ").strip().upper()
                        add_product = f"{id_product} - {status_product}"
                        order_list.append(product)
                        print("Thêm thành công")
                    case 2:
                        update_index = input("Nhập vị trí đơn hàng cần sửa: ").strip().upper()
                        for i in range(1, len(order_list) + 1):
                            if update_index == i:
                                id_product = input("Nhập mã đơn hàng mới: ").strip().upper()
                                status_product = input("Nhập trạng thái đơn hàng mới: ").strip().upper()
                                update_product = f"{id_product} - {status_product}"
                                order_list[i] = update_product
                                print("cập nhật thành công")
                            else:
                                print(" Không tồn tại đơn hàng ở vị trí này")
                    case 3:
                        delete_index = input("Nhập vị trí đơn hàng muốn xóa: ").strip().upper()
                        for i in range(1, len(order_list) + 1):
                            if delete_index == i:
                                screen_delete_index = order_list.pop(delete_index)
                                print(f"Xóa thành công đơn hàng {screen_delete_index}")
                            else:
                                print(" Không tồn tại đơn hàng ở vị trí này")
                    case _:
                        print("Lựa chọn không hợp lệ. Vui lòng nhập lại")

        case 3: 
            pending = 0
            delivering = 0
            completed = 0
            cancelled = 0
            total = 0
            statuses = [order.split("-")[1].strip() for order in order_list]
            for i in range(statuses):
                if statuses[i] == "PENDING":
                    pending += 1
                    total += 1
                elif statuses[i] == "DELIVERING":
                    delivering += 1
                    total += 1    
                elif statuses[i] == "COMPLETED":
                    completed += 1
                    total += 1
                else:
                    cancelled += 1
                    total += 1
                     
            print(f"""
===== THỐNG KÊ ĐƠN HÀNG =====
PENDING: {pending}
DELIVERING: {delivering}
COMPLETED: {completed}
CANCELLED: {cancelled}
Tổng số đơn hàng: {total}
""")

        case _:
            print("Lựa chọn không hợp lệ. Vui lòng nhập lại")
    