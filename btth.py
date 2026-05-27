branch_names = ["Highlands Nhà Thờ", "Highlands Bà Triệu", "Highlands Nguyễn Du", "Highlands Landmark 81", "Highlands Trần Hưng Đạo"]
daily_revenues = [15500000, 28000000, 9200000, 45000000, 11000000] #(Đơn vị: VNĐ)
target_achieved = [True, True, False, True, False] #(True là Đạt chỉ tiêu, False là Không đạt)

while True: 
    print(
'''
===== HỆ THỐNG QUẢN LÝ DOANH THU HIGHLANDS =====
1. Hiển thị báo cáo doanh thu tổng hợp
2. Thống kê chi nhánh Cao nhất / Thấp nhất
3. Lọc danh sách cơ sở kém (Không đạt chỉ tiêu)
4. Thoát chương trình
================================================
''')
    choice = input('Nhập lựa chọn của bạn (1-4): ')
    print()
    match choice:
        case '1':
            print('--- BÁO CÁO DOANH THU TỔNG HỢP ---')
            print(f"{'Tên Cơ Sở':<30} | {'Doanh Thu':<15} | {'Trạng Thái'}")
            print("-" * 65)
            for i, branch in enumerate(branch_names):
                print(f"{branch_names[i]:<30} | {daily_revenues[i]:<15} | {'Đạt' if target_achieved[i] else 'Không đạt':<10}")
            print("-" * 65)
            print(f'TỔNG DOANH THU TOÀN VÙNG: {sum(daily_revenues):,} VNĐ')
        case '2':
            print('--- THỐNG KÊ CƠ SỞ NỔI BẬT ---')
            max_revenue = max(daily_revenues)
            max_index = daily_revenues.index(max_revenue)
            max_branch = branch_names[max_index]
            
            min_revenue = min(daily_revenues)
            min_index = daily_revenues.index(min_revenue)
            min_branch = branch_names[min_index]
            
            print(f"Chi nhánh có doanh thu CAO NHẤT: {max_branch} ({max_revenue:,} VNĐ)")
            print(f"Chi nhánh có doanh thu THẤP NHẤT: {min_branch} ({min_revenue:,} VNĐ)")
        case '3':
            failed_branches = []
            for i, branch in enumerate(branch_names):
                if not target_achieved[i]:
                    failed_branches.append(branch)
            print('--- DANH SÁCH CƠ SỞ CẦN HỖ TRỢ TRA CỨU ĐƯỢC ---')
            print(failed_branches)
        case '4':
            print('Hệ thống ghi nhận dữ liệu hoàn tất. Tạm biệt!')
            break
        case _:
            print('[Loi] Lua chon khong hop le, vui long nhap lai so tu 1 den 4!')