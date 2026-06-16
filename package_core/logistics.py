import math

def dispaly_plane(flight_list):
    if len(flight_list) == 0:
        print('Không có chuyến bay nào trong danh sách')
    else:
        water = 0;
        print('----- DANH SÁCH CHUYẾN BAY & HẬU CẦN -----')
        for i in range(0,len(flight_list)):
            water = math.ceil(flight_list[i]['passengers']/10)
            print(f'{i+1}. Mã: {flight_list[i]['flight_id'] :<10} | Khởi hành: {flight_list[i]["depart_time"]} | Số khách: {flight_list[i]["passengers"]}| Dự phòng: {water} thùng nước')