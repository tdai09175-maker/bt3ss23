import datetime
import os

def eta(flight_list):
    search_id = input('Bạn hãy nhập chuyến bay cần tính toán:').strip().upper()
    flag=False
    for i in range(0,len(flight_list)):
        if(search_id==flight_list[i]['flight_id']):
            flag=True
            print(f'Chuyến bay cất cánh lúc:{flight_list[i]['depart_time']}')
            depart_time = datetime.datetime.strptime(flight_list[i]['depart_time'],'%Y-%m-%d %H:%M:%S')
            landing_time = depart_time + datetime.timedelta(minutes=flight_list[i]['duration_min'])
            print('Thời gian hạ cánh:',landing_time)
    
    if not flag:
        print('Không tìm thấy chuyến bay')

def check_os():
    print('=======Khởi tạo thư mục hệ thống========');
    folder_name='active.log'

    if not os.path.exists(folder_name):
        print('Tiến hành tạo thư mục')
        os.mkdir(folder_name)
        print('Tạo thành công')
    
    else:
        print('Thư mục đã có r')