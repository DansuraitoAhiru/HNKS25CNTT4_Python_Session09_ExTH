branch_names = ["Highlands Nhà Thờ", "Highlands Bà Triệu", "Highlands Nguyễn Du", "Highlands Landmark 81", "Highlands Trần Hưng Đạo"]
daily_revenues = [15500000, 28000000, 9200000, 45000000, 11000000]
target_achieved = [True, True, False, True, False]

while True:
    choice = input("""\n===== HỆ THỐNG QUẢN LÝ DOANH THU HIGHLANDS =====
1. Hiển thị báo cáo doanh thu tổng hợp
2. Thống kê chi nhánh Cao nhất / Thấp nhất
3. Lọc danh sách cơ sở kém (Không đạt chỉ tiêu)
4. Thoát chương trình
================================================
Nhập lựa chọn của bạn (1-4): """).strip()
    match choice:
        case "1":
            print("\n--- BÁO CÁO DOANH THU TỔNG HỢP ---")
            print(f"{'Tên Cơ Sở':<24}| {'Doanh thu':<15}| {'Trạng thái'}")
            print("------------------------------------------------------")
            for i in range(len(branch_names)):
                print(f'{branch_names[i]:<24}| {daily_revenues[i]:<15}| {"Đạt" if target_achieved[i] else "Không đạt"}')
            print("------------------------------------------------------")
            print(f"=> TỔNG DOANH THU TOÀN VÙNG: {sum(daily_revenues)} VND")

        case "2":
            max_index = daily_revenues.index(max(daily_revenues))
            min_index = daily_revenues.index(min(daily_revenues))
            print(f"Cở sở có doanh thu CAO NHẤT: {branch_names[max_index]} ({daily_revenues[max_index]} VND)")
            print(f"Cở sở có doanh thu THẤP NHẤT: {branch_names[min_index]} ({daily_revenues[min_index]} VND)")
        case "3":
            failed_branches = []
            for i in range(len(branch_names)):
                if target_achieved[i] == False:
                    failed_branches.append(branch_names[i])
            print("--- DANH SÁCH CƠ SỞ CẦN HỖ TRỢ TRA CỨU ĐƯỢC ---")
            print(f"{failed_branches}")
        case "4":
            print("Hệ thống ghi nhận dữ liệu hoàn tất. Tạm biệt!")
            break
        case _:
            print("[Lỗi]: Lựa chọn không hợp lệ, vui lòng nhập lại số từ 1 đến 4!")