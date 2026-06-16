import datetime
def validate(id_input:str,flight_list):
    id_add = input(id_input).strip().upper()
    if id_add =='':
        print('Không được để trống')
    flag=False
    for i in range(0,len(flight_list)):
        if id_add == flight_list[i]['flight_id']:
            flag=True
            print('Id bị trùng r')
            break
    if not flag:
        return id_add
def add_plane(flight_list):
    print('----- TIẾP NHẬN CHUYẾN BAY MỚI -----')
    id_Add = validate('Bạn hãy nhập id cần nhập:',flight_list)
    try:
        quantity = int(input('Bạn hãy nhập số lượng hành khác:'))
    except ValueError:
        print('Không được nhập chữ')
        return id_Add
    date = input('Bạn hãy nhập thời gian cất cánh:')
    try:
       datetime.datetime.strptime(date,'%Y-%m-%d %H:%M:%S')
    except ValueError:
        print('Hãy nhập đúng định dạng')
        return
    
    plane_time = input('Hãy nhập thời gian bay:')
    if plane_time == '':
        print('Không được để trống')
    else:
        new_flight={
            "flight_id": id_Add, "passengers": quantity,  "depart_time": date, "duration_min": int(plane_time)
        }
        flight_list.append(new_flight)
        print('Thêm thành công')