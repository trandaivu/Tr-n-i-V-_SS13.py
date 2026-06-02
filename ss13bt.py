parking_lot = []
next_id = 1

# Vòng lặp chính của chương trình
while True:

    # Hiển thị menu chức năng
    print("\n" + "=" * 40)
    print("      QUẢN LÝ BÃI GIỮ XE")
    print("=" * 40)
    print(" [1] Check-in xe")
    print(" [2] Danh sách xe trong bãi")
    print(" [3] Tìm kiếm xe")
    print(" [4] Check-out xe")
    print(" [5] Thoát chương trình")
    print("=" * 40)

    # Kiểm tra lựa chọn người dùng
    try:
        choice = int(input("Nhập lựa chọn: "))
    except:
        print("ERR-05: [Lỗi]: Lựa chọn không hợp lệ. Vui lòng nhập từ 1-5!")
        continue

    # =========================
    # CHỨC NĂNG CHECK-IN XE
    # =========================
    if choice == 1:

        # Nhập biển số xe
        plate = input("Nhập biển số: ")

        # Kiểm tra biển số rỗng
        if plate == "":
            print("[Lỗi]: Biển số không được để trống!")
            continue

        # Kiểm tra biển số đã tồn tại chưa
        duplicate = False
        for vehicle in parking_lot:
            if vehicle["plate"] == plate:
                duplicate = True
                break

        if duplicate:
            print("ERR-01: [Lỗi]: Xe với biển số này đã tồn tại trong bãi!")
            continue

        # Nhập loại xe
        while True:
            try:
                vehicle_type = int(
                    input("Nhập loại xe (1: Xe máy, 2: Ô tô): "))
                if vehicle_type == 1 or vehicle_type == 2:
                    break
                print("ERR-02: [Lỗi]: Loại xe không hợp lệ!")
            except:
                print("ERR-02: [Lỗi]: Loại xe không hợp lệ!")

        # Nhập giờ vào
        while True:
            try:
                entry_time = int(input("Nhập giờ vào (0-24): "))
                if 0 <= entry_time <= 24:
                    break
                print("[Lỗi]: Giờ vào phải từ 0 đến 24!")
            except:
                print("[Lỗi]: Giờ vào phải là số!")

        # Tạo bản ghi xe mới
        vehicle = {
            "id": next_id,
            "plate": plate,
            "type": vehicle_type,
            "entry_time": entry_time
        }

        # Thêm xe vào bãi
        parking_lot.append(vehicle)

        print(f"[Thành công]: Xe {plate} đã được đăng ký vào bãi.")
        next_id += 1

    # =========================
    # CHỨC NĂNG HIỂN THỊ DANH SÁCH XE
    # =========================
    elif choice == 2:

        # Kiểm tra bãi xe có trống không
        if len(parking_lot) == 0:
            print("[Bãi xe hiện đang trống]")
        else:
            # In tiêu đề bảng
            print(
                f"{'ID':<5}"
                f"{'BIỂN SỐ':<15}"
                f"{'LOẠI XE':<12}"
                f"{'GIỜ VÀO':<10}"
            )

            # Hiển thị danh sách xe
            for vehicle in parking_lot:
                vehicle_name = "Xe máy"
                if vehicle["type"] == 2:
                    vehicle_name = "Ô tô"

                print(
                    f"{vehicle['id']:<5}"
                    f"{vehicle['plate']:<15}"
                    f"{vehicle_name:<12}"
                    f"{vehicle['entry_time']:<10}")

    # =========================
    # CHỨC NĂNG TÌM KIẾM XE
    # =========================
    elif choice == 3:

        # Kiểm tra bãi xe trống
        if len(parking_lot) == 0:
            print("[Bãi xe hiện đang trống]")
            continue

        # Nhập biển số cần tìm
        plate = input("Nhập biển số cần tìm: ")

        found = False

        # Tìm kiếm xe theo biển số
        for vehicle in parking_lot:
            if vehicle["plate"] == plate:
                found = True

                vehicle_name = "Xe máy"
                if vehicle["type"] == 2:
                    vehicle_name = "Ô tô"

                # Hiển thị thông tin xe
                print("\n===== THÔNG TIN XE =====")
                print(f"ID: {vehicle['id']}")
                print(f"Biển số: {vehicle['plate']}")
                print(f"Loại xe: {vehicle_name}")
                print(f"Giờ vào: {vehicle['entry_time']}")
                break

        # Không tìm thấy xe
        if found == False:
            print(f"ERR-04: [Lỗi]: Không tìm thấy biển số {plate} trong hệ thống!")

    # =========================
    # CHỨC NĂNG CHECK-OUT XE
    # =========================
    elif choice == 4:

        # Kiểm tra bãi xe trống
        if len(parking_lot) == 0:
            print("[Bãi xe hiện đang trống]")
            continue

        # Nhập biển số cần check-out
        plate = input("Nhập biển số cần check-out: ")

        found = False

        # Tìm xe trong bãi
        for vehicle in parking_lot:
            if vehicle["plate"] == plate:
                found = True

                # Nhập giờ ra
                while True:
                    try:
                        exit_time = int(input("Nhập giờ ra (0-24): "))

                        if exit_time < 0 or exit_time > 24:
                            print("[Lỗi]: Giờ ra phải từ 0 đến 24!")
                            continue

                        if exit_time >= vehicle["entry_time"]:
                            break

                        print("ERR-03: [Lỗi]: Giờ ra phải sau hoặc bằng giờ vào!")
                    except:
                        print("[Lỗi]: Giờ ra phải là số!")

                # Tính thời gian gửi xe
                duration = exit_time - vehicle["entry_time"]

                # Tính phí gửi xe
                if vehicle["type"] == 1:
                    fee = duration * 5000
                else:
                    fee = duration * 10000

                # Hiển thị hóa đơn
                print("\n===== THANH TOÁN =====")
                print(f"Biển số: {plate}")
                print(f"Số giờ gửi: {duration}")
                print(f"Phí gửi xe: {fee} VNĐ")

                # Xóa xe khỏi bãi
                parking_lot.remove(vehicle)

                print(f"[Thành công]: Xe {plate} đã check-out khỏi bãi.")
                break

        # Không tìm thấy xe
        if found == False:
            print(f"ERR-04: [Lỗi]: Không tìm thấy biển số {plate} trong hệ thống!")

    # =========================
    # THOÁT CHƯƠNG TRÌNH
    # =========================
    elif choice == 5:
        print("Đã thoát chương trình.")
        break

    # Lựa chọn không hợp lệ
    else:
        print("ERR-05: [Lỗi]: Lựa chọn không hợp lệ. Vui lòng nhập từ 1-5!")