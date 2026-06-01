saving_accounts = [
    {
        "account_id": "STK001",
        "customer_name": "Nguyễn Văn An",
        "balance": 50000000,
        "term_months": 6,
        "interest_rate": 6.5,
        "status": "active"
    },
    {
        "account_id": "STK002",
        "customer_name": "Trần Thị Bình",
        "balance": 120000000,
        "term_months": 12,
        "interest_rate": 7.2,
        "status": "active"
    }
]

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ TÀI KHOẢN TIẾT KIỆM TECHBANK =====")
    print("1. Xem danh sách sổ tiết kiệm")
    print("2. Mở sổ tiết kiệm mới")
    print("3. Cập nhật thông tin sổ tiết kiệm")
    print("4. Tất toán hoặc xóa sổ tiết kiệm")
    print("5. Tính lãi dự kiến khi đến hạn")
    print("6. Kiểm tra điều kiện rút trước hạn")
    print("7. Thoát chương trình")

    choice = input("Chọn chức năng: ")

    if not choice.isdigit() or int(choice) < 1 or int(choice) > 7:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại")
        continue
    choice = int(choice)

    match choice:
        case 1:
            if len(saving_accounts) == 0:
                print("Danh sách sổ tiết kiệm hiện đang trống")
            else:
                print("Danh sách sổ tiết kiệm:")
                for i in range(len(saving_accounts)):
                    acc = saving_accounts[i]
                    print(
                        f"{i+1}. Mã sổ: {acc['account_id']} | "
                        f"Khách hàng: {acc['customer_name']} | "
                        f"Số tiền gửi: {acc['balance']} | "
                        f"Kỳ hạn: {acc['term_months']} tháng | "
                        f"Lãi suất: {acc['interest_rate']}%/năm | "
                        f"Trạng thái: {acc['status']}"
                    )

        case 2:
            account_id = input("Nhập mã sổ tiết kiệm: ").strip().upper()
            customer_name = input("Nhập tên khách hàng: ").strip()
            if customer_name == "":
                print("Tên khách hàng không được để trống")
                continue

            found = False
            for acc in saving_accounts:
                if acc["account_id"] == account_id:
                    found = True
                    break

            if found:
                print("Mã sổ tiết kiệm đã tồn tại!")
                continue

            balance = input("Nhập số tiền gửi: ")
            term_months = input("Nhập kỳ hạn gửi theo tháng: ")
            if (not balance.isdigit() or int(balance) <= 0 or not term_months.isdigit() or int(term_months) <= 0):
                print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
                continue

            interest_rate = input("Nhập lãi suất năm: ").strip()
            if (interest_rate.count(".") > 1 or not interest_rate.replace(".", "").isdigit() or float(interest_rate) <= 0):
                print("Lãi suất không hợp lệ!")
                continue

            saving_accounts.append({
                "account_id": account_id,
                "customer_name": customer_name,
                "balance": int(balance),
                "term_months": int(term_months),
                "interest_rate": float(interest_rate),
                "status": "active"
            })
            print("Mở sổ tiết kiệm thành công!")

        case 3:
            account_id = input("Nhập mã sổ tiết kiệm cần cập nhật: ").strip().upper()
            account = {}
            for acc in saving_accounts:
                if acc["account_id"] == account_id:
                    account = acc
                    break

            if account == {}:
                print("Không tìm thấy mã sổ tiết kiệm!")
                continue

            if account["status"] == "closed":
                print("Không thể cập nhật sổ tiết kiệm đã tất toán!")
                continue

            customer_name = input("Nhập tên khách hàng mới: ").strip()
            if customer_name == "":
                print("Tên khách hàng không được để trống")
                continue

            balance = input("Nhập số tiền gửi mới: ")
            term_months = input("Nhập kỳ hạn mới theo tháng: ")
            if (not balance.isdigit() or int(balance) <= 0 or not term_months.isdigit() or int(term_months) <= 0):
                print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
                continue

            interest_rate = input("Nhập lãi suất năm mới: ").strip()
            if (interest_rate.count(".") > 1 or not interest_rate.replace(".", "").isdigit() or float(interest_rate) <= 0):
                print("Lãi suất không hợp lệ!")
                continue

            account["customer_name"] = customer_name
            account["balance"] = int(balance)
            account["term_months"] = int(term_months)
            account["interest_rate"] = float(interest_rate)
            print("Cập nhật thành công!")

        case 4:
            account_id = input("Nhập mã sổ tiết kiệm cần tất toán/xóa: ").strip().upper()
            account = {}
            for acc in saving_accounts:
                if acc["account_id"] == account_id:
                    account = acc
                    break

            if account == {}:
                print("Không tìm thấy mã sổ tiết kiệm")
                continue

            account["status"] = "closed"
            print("Tất toán sổ tiết kiệm thành công!")

        case 5:
            account_id = input("Nhập mã sổ tiết kiệm cần tính lãi: ").strip().upper()
            account = {}
            for acc in saving_accounts:
                if acc["account_id"] == account_id:
                    account = acc
                    break

            if account == {}:
                print("Không tìm thấy mã sổ tiết kiệm")
                continue

            if account["status"] == "closed":
                print("Không thể thao tác với sổ tiết kiệm đã tất toán")
                continue

            interest = (account["balance"] * account["interest_rate"] / 100 * account["term_months"] / 12)
            total = account["balance"] + interest
            print(f"Tiền lãi dự kiến: {interest}")
            print(f"Tổng tiền nhận khi đến hạn: {total}")

        case 6:
            account_id = input("Nhập mã sổ tiết kiệm cần kiểm tra: ").strip().upper()
            account = {}
            for acc in saving_accounts:
                if acc["account_id"] == account_id:
                    account = acc
                    break

            if account == {}:
                print("Không tìm thấy mã sổ tiết kiệm")
                continue

            if account["status"] == "closed":
                print("Không thể thao tác với sổ tiết kiệm đã tất toán")
                continue

            actual_months = input("Nhập số tháng thực gửi: ")
            if not actual_months.isdigit() or int(actual_months) <= 0:
                print("Số tháng thực gửi không hợp lệ!")
                continue
            actual_months = int(actual_months)

            if actual_months < account["term_months"]:
                rate = 0.5
                print("Khách hàng rút trước hạn")
            else:
                rate = account["interest_rate"]
                print("Khách hàng đủ điều kiện hưởng lãi đúng hạn")

            interest = (account["balance"] * rate / 100 * actual_months / 12)
            total = account["balance"] + interest
            print(f"Tiền lãi thực nhận: {interest}")
            print(f"Tổng tiền thực nhận: {total}")

        case 7:
            print("Thoát chương trình!")
            break