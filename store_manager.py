#!/usr/bin/env python3

def add_product(products_list):
    pass

def update_price(products_list):
    pass

def main():
    pass

products = [
    {'id': 'P01', 'name': 'Coca Cola', 'price': 15000},
    {'id': 'P02', 'name': 'Bánh mì', 'price': 20000}
]


while True:
    print('\n' + '=' * 40)
    print('Quản lý cửa hàng tiện lợi')
    print('1. Xem danh sách sản phẩm')
    print('2. Thêm mới một sản phẩm')
    print('3. Cập nhật giá sản phẩm')
    print('4. Thoát')
    print('=' * 40)

    choice = input('Chọn chức năng (1-4): ').strip()

    if choice == '1':
        # Show products
        if not products:
            print('Cửa hàng hiện chưa có sản phẩm nào!')
        else:
            id_width = max(len('ID'), max((len(p['id']) for p in products), default=0))
            name_width = max(len('Tên sản phẩm'), max((len(p['name']) for p in products), default=0))
            price_header = 'Giá bán'
            price_width = max(len(price_header), max((len(str(p['price'])) for p in products), default=0))

            print(f"{ 'ID'.ljust(id_width) }  { 'Tên sản phẩm'.ljust(name_width) }  { price_header.rjust(price_width) }")
            print('-' * (id_width + name_width + price_width + 4))
            for p in products:
                print(f"{ p['id'].ljust(id_width) }  { p['name'].ljust(name_width) }  { str(p['price']).rjust(price_width) }")

    elif choice == '2':
        # Add product
        while True:
            prod_id = input('Nhập ID sản phẩm: ').strip()
            if not prod_id:
                print('ID không được để trống. Vui lòng nhập lại.')
                continue
            if any(p['id'] == prod_id for p in products):
                print(f"ID '{prod_id}' đã tồn tại. Vui lòng nhập ID khác.")
                continue
            break

        while True:
            name = input('Nhập Tên sản phẩm: ').strip()
            if not name:
                print('Tên sản phẩm không được để trống. Vui lòng nhập lại.')
                continue
            break

        while True:
            price_str = input('Nhập Giá bán (số nguyên > 0): ').strip()
            try:
                price = int(price_str)
                if price <= 0:
                    print('Giá bán phải là số nguyên lớn hơn 0. Vui lòng nhập lại.')
                    continue
            except ValueError:
                print('Giá bán phải là số nguyên. Vui lòng nhập lại.')
                continue
            break

        products.append({'id': prod_id, 'name': name, 'price': price})
        print('Thêm sản phẩm thành công!')

    elif choice == '3':
        # Update price
        prod_id = input('Nhập ID sản phẩm cần cập nhật giá: ').strip()
        found = None
        for p in products:
            if p['id'] == prod_id:
                found = p
                break

        if not found:
            print(f"Không tìm thấy sản phẩm có mã {prod_id}!")
        else:
            while True:
                price_str = input(f"Nhập Giá bán mới cho {found['name']} (số nguyên > 0): ").strip()
                try:
                    price = int(price_str)
                    if price <= 0:
                        print('Giá bán phải là số nguyên lớn hơn 0. Vui lòng nhập lại.')
                        continue
                except ValueError:
                    print('Giá bán phải là số nguyên. Vui lòng nhập lại.')
                    continue
                break

            found['price'] = price
            print('Cập nhật giá thành công!')

    elif choice == '4':
        print('Thoát chương trình. Tạm biệt!')
        break

    else:
        print('Lựa chọn không hợp lệ. Vui lòng chọn 1-4.')
