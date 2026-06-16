products = [
    {'id': 'P01', 'name': 'Coca Cola', 'price': 15000},
    {'id': 'P02', 'name': 'Bánh mì', 'price': 20000}
]

while True:
    print("Quản lý cửa hàng - MINI STORE")
    print("1. Xem danh sách sản phẩm hiện có")
    print("2. Thêm mới một sản phẩm")
    print("3. Cập nhật giá sản phẩm theo ID")
    print("4. Thoát chương trình")

    choice = input("Lựa chọn của bạn: ")

    if choice == '1':
        if len(products) == 0:
            print("Không có sản phẩm nào trong cửa hàng.")
            continue
        else:
            print("ID | Tên | Giá")
            for product in products:
                print(f"{product['id']} | {product['name']} | {product['price']}")

    elif choice == '2':
        while True:
            product_id = input("Nhập id: ").strip()
            if product_id == "":
                print("ID không được để trống")
            else:
                break

        while True:
            product_name = input("Nhập tên sản phẩm: ").strip()
            if product_name == "":
                print("Tên sản phẩm không được để trống")
            else:
                break

        while True:
            try:
                product_price = int(input("Nhập giá sản phẩm: "))
                if product_price > 0:
                    break
                else:
                    print("Giá phải lớn hơn 0")
            except ValueError:
                print("Giá phải là một số nguyên")

        products.append({'id': product_id, 'name': product_name, 'price': product_price})
        print("Thêm sản phẩm thành công")

    elif choice == "3":
        product_id = input("Nhập id sản phẩm cần cập nhật: ")

        found = False

        for product in products:
            if product["id"] == product_id:
                found = True
                while True:
                    try:
                        new_price = int(input("Nhập giá mới: "))
                        if new_price > 0:
                            product["price"] = new_price
                            print("Cập nhật giá sản phẩm thành công")
                            break
                        else:
                            print("Giá phải lớn hơn 0")
                    except ValueError:
                        print("Giá phải là số nguyên")
                break

        if not found:
            print(f"Ko tìm thấy sản phẩm có mã {product_id}")

    elif choice == '4':
        print("Cảm ơn bạn đã sử dụng phần mềm")
        print("[Chương trình kết thúc]")
        break

