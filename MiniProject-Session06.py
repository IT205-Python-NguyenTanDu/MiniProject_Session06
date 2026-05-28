# Phần 1: Khởi tạo hệ thống

laptop_stock = 0
phone_stock = 0
tablet_stock = 0

low_stock_limit = 10
max_display_star = 20


# Phần 2: Menu hệ thống

while True:

    print("\n===== HỆ THỐNG QUẢN LÝ KHO =====")
    print("1. Xem báo cáo tồn kho")
    print("2. Nhập kho")
    print("3. Xuất kho")
    print("4. Cảnh báo tồn kho thấp")
    print("5. Thoát chương trình")

    menu_choice = input("Nhập lựa chọn: ")

    # Validate lựa chọn menu
    while menu_choice.isdigit() == False:
        print("Vui lòng nhập đúng kiểu dữ liệu số!")
        menu_choice = input("Nhập lại lựa chọn: ")

    menu_choice = int(menu_choice)

    # Phần 3: Xem báo cáo tồn kho

    if menu_choice == 1:

        print("\n===== BÁO CÁO TỒN KHO =====")

        # Laptop
        print("Laptop (", laptop_stock, "): ", end="", sep="")

        if laptop_stock > max_display_star:
            for i in range(max_display_star):
                print("*", end="")
            print("...")
        else:
            for i in range(laptop_stock):
                print("*", end="")
            print()

        # Điện thoại
        print("Điện thoại (", phone_stock, "): ", end="", sep="")

        if phone_stock > max_display_star:
            for i in range(max_display_star):
                print("*", end="")
            print("...")
        else:
            for i in range(phone_stock):
                print("*", end="")
            print()

        # Máy tính bảng
        print("Máy tính bảng (", tablet_stock, "): ", end="", sep="")

        if tablet_stock > max_display_star:
            for i in range(max_display_star):
                print("*", end="")
            print("...")
        else:
            for i in range(tablet_stock):
                print("*", end="")
            print()

    # Phần 4: Nhập kho

    elif menu_choice == 2:

        print("\n===== NHẬP KHO =====")
        print("1. Laptop")
        print("2. Điện thoại")
        print("3. Máy tính bảng")

        product_choice = input("Chọn sản phẩm cần nhập: ")

        # Validate sản phẩm
        while product_choice.isdigit() == False:
            print("Vui lòng nhập đúng kiểu dữ liệu số!")
            product_choice = input("Nhập lại sản phẩm: ")

        product_choice = int(product_choice)

        quantity = input("Nhập số lượng cần thêm: ")

        # Validate kiểu dữ liệu
        while quantity.isdigit() == False:
            print("Vui lòng nhập đúng kiểu dữ liệu số!")
            quantity = input("Nhập lại số lượng: ")

        quantity = int(quantity)

        # Validate số âm
        while quantity < 0:
            print("Số lượng không hợp lệ, vui lòng nhập lại!")

            quantity = input("Nhập lại số lượng: ")

            while quantity.isdigit() == False:
                print("Vui lòng nhập đúng kiểu dữ liệu số!")
                quantity = input("Nhập lại số lượng: ")

            quantity = int(quantity)

        if product_choice == 1:
            laptop_stock += quantity
            print("Nhập kho Laptop thành công!")

        elif product_choice == 2:
            phone_stock += quantity
            print("Nhập kho Điện thoại thành công!")

        elif product_choice == 3:
            tablet_stock += quantity
            print("Nhập kho Máy tính bảng thành công!")

        else:
            print("Sản phẩm không hợp lệ!")

    # Phần 5: Xuất kho

    elif menu_choice == 3:

        print("\n===== XUẤT KHO =====")
        print("1. Laptop")
        print("2. Điện thoại")
        print("3. Máy tính bảng")

        product_choice = input("Chọn sản phẩm cần xuất: ")

        # Validate sản phẩm
        while product_choice.isdigit() == False:
            print("Vui lòng nhập đúng kiểu dữ liệu số!")
            product_choice = input("Nhập lại sản phẩm: ")

        product_choice = int(product_choice)

        quantity = input("Nhập số lượng cần xuất: ")

        # Validate kiểu dữ liệu
        while quantity.isdigit() == False:
            print("Vui lòng nhập đúng kiểu dữ liệu số!")
            quantity = input("Nhập lại số lượng: ")

        quantity = int(quantity)

        # Validate số âm
        while quantity < 0:
            print("Số lượng không hợp lệ, vui lòng nhập lại!")

            quantity = input("Nhập lại số lượng: ")

            while quantity.isdigit() == False:
                print("Vui lòng nhập đúng kiểu dữ liệu số!")
                quantity = input("Nhập lại số lượng: ")

            quantity = int(quantity)

        if product_choice == 1:

            if quantity > laptop_stock:
                print("Không đủ hàng!")
            else:
                laptop_stock -= quantity
                print("Xuất kho Laptop thành công!")

        elif product_choice == 2:

            if quantity > phone_stock:
                print("Không đủ hàng!")
            else:
                phone_stock -= quantity
                print("Xuất kho Điện thoại thành công!")

        elif product_choice == 3:

            if quantity > tablet_stock:
                print("Không đủ hàng!")
            else:
                tablet_stock -= quantity
                print("Xuất kho Máy tính bảng thành công!")

        else:
            print("Sản phẩm không hợp lệ!")

    # Phần 6: Cảnh báo tồn kho thấp

    elif menu_choice == 4:

        print("\n===== CẢNH BÁO TỒN KHO =====")

        if laptop_stock < low_stock_limit:
            print(
                "[CẢNH BÁO] Laptop sắp hết (Chỉ còn",
                laptop_stock,
                "sản phẩm)"
            )

        if phone_stock < low_stock_limit:
            print(
                "[CẢNH BÁO] Điện thoại sắp hết (Chỉ còn",
                phone_stock,
                "sản phẩm)"
            )

        if tablet_stock < low_stock_limit:
            print(
                "[CẢNH BÁO] Máy tính bảng sắp hết (Chỉ còn",
                tablet_stock,
                "sản phẩm)"
            )

    # Phần 7: Thoát chương trình

    elif menu_choice == 5:
        print("Đã thoát chương trình!")
        break

    # Phần 8: Bắt lỗi menu không hợp lệ

    else:
        print("Lựa chọn không hợp lệ!")