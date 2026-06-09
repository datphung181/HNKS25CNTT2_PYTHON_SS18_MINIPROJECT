players = [
    {
        'player_id': 'CT001',
        'player_name': 'Nguyen Quang Hai',
        'match': 10,
        'goal': 5,
        'assist': 4,
        'perform': 33,
        'classification': "Trụ cột đội bóng"
    }
]

def valid_input(value):
    value = value.strip()

    if value == '':
        return False

    try:
        match = int(value)
        return 0 <= match <= 50
    except ValueError:
        return True
    
def chk_goal_assist(value):
    value = value.strip()

    if value == '':
        return False
    if int(value) < 0:
        return False
    else:
        return True

def chk_duplicate(player_id, player_list):
    for player in player_list:
        if player["player_id"] == player_id:
            return True
    return False

def calc_perform (match, goal, assist):
    match = int(match)
    goal = int(goal)
    assist = int(assist)
    perform = (match * 1) + (goal * 3) + (assist * 2)
    return perform


def calc_classification(perform):
    perform = int(perform)

    if perform >= 50:
        classification = "Ngôi sao đẳng cấp"
    elif perform >= 30:
        classification = "Trụ cột đội bóng"
    elif perform >= 15:
        classification = "Dự bị chiến lược"
    else:
        classification = "Cần thanh lý / Cho mượn"

    return classification




def show_players():
    print("-----Danh Sách Cầu Thủ-----")
    print(f"""{'Mã CT':<10} | {'Họ tên':<20} | {'Số trận':<10} | {'Bàn thắng':<10} | {'Kiến tạo':<10} | {'Điểm hiệu suất':<20} | {'Phân loại phong độ':<15} """)
    print('-' * 120)
    for player in players:
        print(f"""{player['player_id']:<10} | {player['player_name']:<20} | {player['match']:<10} | {player['goal']:<10} | {player['assist']:<10} | {player['perform']:<20} | {player['classification']:<15} """)


def accept_new_player():
    while True:
        id_input = input('Mời bạn nhập mã ct mới: ').strip().upper()
        if not valid_input(id_input):
            print('ID không được để trống! Vui lòng nhập lại')
            continue
        if chk_duplicate(id_input, players):
            print('Mã CT này đã có trong hệ thống! Vui lòng nhập lại')
            continue
        break

    while True:
        name_input = input('Mời bạn nhập tên cầu thủ mới: ')
        if not valid_input(name_input):
            print('Tên không được để trống! Vui lòng nhập lại')
            continue
        if name_input.isdigit():
            print('Tên không được chứa toàn bộ số! Vui lòng nhập lại')
        break

    while True:
        match_input = input('Mời bạn nhập số trận thi đấu: ')
        if not valid_input(match_input):
            print('Số trận không hợp lệ! Vui lòng nhập lại')
            continue
        break

    while True:
        goal_input = input('Mời bạn nhập bàn thắng:')
        if not chk_goal_assist(goal_input):
            print('Bàn thắng không hợp lệ! Vui lòng nhập lại')
            continue
        break

    while True:
        assist_input = input('Mời bạn nhập bàn kiến tạo:')
        if not chk_goal_assist(assist_input):
            print('Bàn kiến tạo không hợp lệ! Vui lòng nhập lại')
            continue
        break

    new_perform = calc_perform(match_input, goal_input, assist_input)

    new_classification = calc_classification(new_perform)

    new_player = {
        'player_id': id_input,
        'player_name': name_input,
        'match': match_input,
        'goal': goal_input,
        'assist': assist_input,
        'perform': new_perform,
        'classification': new_classification
    }

    players.append(new_player)

    print('ĐÃ THÊM CẦU THỦ MỚI THÀNH CÔNG! \n')


def update_player():
    print('-----CẬP NHẬT THÔNG SỐ CẦU THỦ-----')

    while True:
        find_id = input('Mời bạn nhập mã ct muốn tìm: ').strip().upper()

        for player in players:
            if player["player_id"] == find_id:

                while True:
                    match_input = input('Mời bạn nhập số trận thi đấu: ')
                    if not valid_input(match_input):
                        print('Số trận không hợp lệ! Vui lòng nhập lại')
                        continue
                    break

                while True:
                    goal_input = input('Mời bạn nhập bàn thắng:')
                    if not chk_goal_assist(goal_input):
                        print('Bàn thắng không hợp lệ! Vui lòng nhập lại')
                        continue
                    break

                while True:
                    assist_input = input('Mời bạn nhập bàn kiến tạo:')
                    if not chk_goal_assist(assist_input):
                        print('Bàn kiến tạo không hợp lệ! Vui lòng nhập lại')
                        continue
                    break

                player['match'] = match_input
                player['goal'] = goal_input
                player['assist'] = assist_input
                player['perform'] = calc_perform(match_input, goal_input, assist_input)
                player['classification'] = calc_classification(player['perform'])

                print('ĐÃ CẬP NHẬT THÀNH CÔNG!')
                return
        
        print('KHÔNG TÌM THẤY MÃ CT NÀY!')


def delete_player():
    print('-----XÓA CẦU THỦ-----')
    while True:
        find_id = input('Mời bạn nhập mã ct muốn xóa: ').strip().upper()

        for player in players:
            if player["player_id"] == find_id:
                while True:
                    confirm = input('Bạn có chắc chắn muốn xóa hay không! Có(Y) / Không(N): ').strip().upper()

                    match confirm:
                        case 'Y':
                            players.remove(player)
                            print('XÓA THÀNH CÔNG')
                            return
                        case 'N':
                            print('HỦY XÓA!')
                            return
                        case _:
                            print('Mời bạn nhập đúng yêu cầu')
        print('KHÔNG TÌM THẤY MÃ CT NÀY!')

def find_player():
    while True:
        choice = input('''
-----TÌM KIẾM CẦU THỦ----
1. Tìm theo tên
2. Tìm theo ID
''')
        match choice:
            case '1':
                while True:
                    find_name = input('Mời bạn nhập tên cầu thủ muốn tìm: ').strip()
                    if not valid_input(find_name):
                        print('KHÔNG ĐƯỢC ĐỂ TRỐNG')
                        continue

                    found = False

                    for player in players:
                        if player['player_name'].lower() == find_name.lower():
                            found = True

                            print(f"{'Mã CT':<10} | {'Họ tên':<20} | {'Số trận':<10} | {'Bàn thắng':<10} | {'Kiến tạo':<10} | {'Điểm hiệu suất':<20} | {'Phân loại phong độ':<15}")
                            print('-' * 120)

                            print(f"{player['player_id']:<10} | {player['player_name']:<20} | {player['match']:<10} | {player['goal']:<10} | {player['assist']:<10} | {player['perform']:<20} | {player['classification']:<15}")

                    if not found:
                        print('KHÔNG TÌM THẤY CẦU THỦ!')
                        continue
                    return
            
            case '2':
                while True: 
                    find_id = input('Mời bạn nhập mã ct muốn tìm: ').strip().upper()

                    if not valid_input(find_id):
                        print('KHÔNG ĐƯỢC ĐỂ TRỐNG')
                        continue

                    found = False


                    for player in players:
                        if player["player_id"] == find_id:
                            found = True

                            print(f"{'Mã CT':<10} | {'Họ tên':<20} | {'Số trận':<10} | {'Bàn thắng':<10} | {'Kiến tạo':<10} | {'Điểm hiệu suất':<20} | {'Phân loại phong độ':<15}")
                            print('-' * 120)

                            print(f"{player['player_id']:<10} | {player['player_name']:<20} | {player['match']:<10} | {player['goal']:<10} | {player['assist']:<10} | {player['perform']:<20} | {player['classification']:<15}")

                    if not found:
                        print('KHÔNG TÌM THẤY CẦU THỦ!')
                        continue
                    return
                
            case _:
                print('Lựa chọn không hợp lệ!')

def stat_player():
    print('-----THỐNG KÊ CẦU THỦ----- \n')

    stats = {
        'Ngôi sao đẳng cấp': 0,
        'Trụ cột đội bóng': 0,
        'Dự bị chiến lược': 0,
        'Cần thanh lý / Cho mượn': 0
    }

    for player in players:
        stats[player['classification']] += 1
    

    for classification, count in stats.items():
        print(f"{classification:<15}: {count}")
    print()



def main ():
    print(f'''
         QUẢN LÝ CẦU THỦ
---------------------------------
1. Hiển thị danh sách cầu thủ
2. Tiếp nhận cầu thủ mới
3. Cập nhật thông tin và chỉ số 
4. Xóa Cầu thủ
5. Tìm kiếm cầu thủ
6. Thống kê phân loại phong độ
7. Thoát hệ thống        
''')
    while True:    
        choice = input('Mời bạn nhập lựa chọn (1-8): ')
        if choice.isdigit():
            choice = int(choice)
        
        match choice:
            case 1:
                show_players()
            case 2:
                accept_new_player()
            case 3:
                update_player()
            case 4:
                delete_player()
            case 5:
                find_player()
            case 6:
                stat_player()
            case 7:
                print('Thoát hệ thống! Chào tạm biệt')
                break
            case _:
                print('Nhập không hợp lệ! Vui lòng nhập đúng yêu cầu')

main()