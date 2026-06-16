from package_core.logistics import dispaly_plane
from package_core.manager import add_plane
from Package_utils.time_helper import eta
from Package_utils.time_helper import check_os
flights = [
    {"flight_id": "RA001", "passengers": 154, "depart_time": "2026-06-15 08:00:00", "duration_min": 120}, # Hà Nội - TP.HCM
    {"flight_id": "RA002", "passengers": 85,  "depart_time": "2026-06-15 13:30:00", "duration_min": 45}   # Hà Nội - Vinh
]


while True:
    print("""===== HỆ THỐNG ĐIỀU HÀNH BAY RIKKEI AVIATION =====
1. Hiển thị lịch trình và Thống kê hậu cần
2. Tiếp nhận chuyến bay mới
3. Tính thời gian hạ cánh dự kiến (ETA)
4. Khởi tạo thư mục lưu trữ log hệ thống
5. Thoát chương trình
==================================================""")
    
    choice =input('Hãy nhập lựa chọn của bạn:')

    match choice:
        case '1':
            dispaly_plane(flights)
        case '2':
            add_plane(flights)
        case '3':
            eta(flights)
        case '4':
            check_os();
        case '5':
            print('Chương trình kết thúc')
            break
        case _:
            print('Lỗi')