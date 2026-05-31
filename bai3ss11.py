product_list = [
    {"product_id": "SP001", "product_name": "Áo polo nam", "price": 299000, "quantity": 20},
    {"product_id": "SP002", "product_name": "Quần kaki nam", "price": 399000, "quantity": 15},
    {"product_id": "SP003", "product_name": "Váy công sở nữ", "price": 459000, "quantity": 10}
]
while True:
    print("\n===== HỆ THỐNG QUẢN LÝ SẢN PHẨM YODY =====")
    print("1. Hiển thị danh sách sản phẩm")
    print("2. Thêm sản phẩm mới")
    print("3. Cập nhật thông tin sản phẩm")
    print("4. Xóa sản phẩm theo mã")
    print("5. Thoát chương trình")
    choice = input("Nhập lựa chọn của bạn: ").strip()
    match choice:
        case "1":
            if not product_list:
                print("Danh sách sản phẩm hiện đang trống.")
            else:
                print("Danh sách sản phẩm hiện tại:")
                for i, p in enumerate(product_list, 1):
                    print(f"{i}. Mã SP: {p['product_id']} | Tên: {p['product_name']} | Giá: {p['price']} | Số lượng: {p['quantity']}")
        case "2":
            pid = input("Nhập mã sản phẩm: ").strip().upper()
            if any(p["product_id"] == pid for p in product_list):
                print("Mã sản phẩm bị trùng")
            else:
                name = input("Nhập tên sản phẩm: ").strip()
                try:
                    price = int(input("Nhập giá sản phẩm: "))
                    quantity = int(input("Nhập số lượng sản phẩm: "))
                    if price <= 0 or quantity <= 0:
                        print("Giá/Số lượng không hợp lệ")
                    else:
                        product_list.append({"product_id": pid, "product_name": name, "price": price, "quantity": quantity})
                        print("Thêm sản phẩm thành công")
                except ValueError:
                    print("Giá/Số lượng không hợp lệ")
        case "3":
            pid = input("Nhập mã sản phẩm cần cập nhật: ").strip().upper()
            product = next((p for p in product_list if p["product_id"] == pid), None)
            if not product:
                print("Không tìm thấy mã sản phẩm cần cập nhật!")
            else:
                product["product_name"] = input("Nhập tên sản phẩm mới: ").strip()
                try:
                    product["price"] = int(input("Nhập giá sản phẩm mới: "))
                    product["quantity"] = int(input("Nhập số lượng tồn kho mới: "))
                    if product["price"] <= 0 or product["quantity"] <= 0:
                        print("Giá/Số lượng không hợp lệ")
                except ValueError:
                    print("Giá/Số lượng không hợp lệ")
        case "4":
            pid = input("Nhập mã sản phẩm cần xóa: ").strip().upper()
            product = next((p for p in product_list if p["product_id"] == pid), None)
            if not product:
                print("Không tìm thấy mã sản phẩm cần xoá!")
            else:
                product_list.remove(product)
                print("Xóa sản phẩm thành công")
        case "5":
            print("Thoát chương trình.")
            break
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
