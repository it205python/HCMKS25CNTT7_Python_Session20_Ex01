""" (1) Phân tích lỗi(Code Review) Hãy trả lời các câu hỏi sau:
Giải thích chi tiết tại sao chương trình lại in ra dòng chữ ZeroDivisionError: division by zero?
-> bởi vì phép tính chia cho 0

Nếu chúng ta tạm xóa ShowMaker khỏi danh sách, thì khi xử lý đến Chovy, 
màn hình Console sẽ in ra thông báo lỗi(Exception) tên là gì? Vì sao?
-> ValueError vì bên dưới có ép kiểu, mà trong Chovy lại có chữ nên sẽ bị lỗi giá trị

Đánh giá về cách đặt tên biến ds, x, n, k, d, a. Theo chuẩn Clean Code, 
bạn nên đổi tên các biến này thành gì để code tự giải thích được ý nghĩa của nó(Self-documenting code)?
-> ds: player_stats, x: player, n: name, k: kills, d: deaths, a: assists

Việc tách công thức tính KDA ra thành một hàm riêng biệt(ví dụ: calculate_kda(kills, deaths, assists)) 
mang lại lợi ích gì theo nguyên tắc DRY(Don't Repeat Yourself)?
-> hàm đó sẽ chỉ đảm nhận việc tính toán KDA

(2) Sửa lỗi (Refactoring) và Bẫy lỗi (Exception Handling) Viết lại source code chuẩn chỉnh theo các yêu cầu sau:
Clean Code: Đổi tên toàn bộ các biến cho rõ nghĩa (Ví dụ: player_stats, name, kills, deaths, assists).
Modular (Tách hàm): Tạo một hàm riêng calculate_kda(kills, deaths, assists) chuyên để tính toán. 
Hàm này sẽ trả về (return) giá trị KDA.
Exception Handling: Trong hàm xử lý chính, sử dụng try...except để bẫy 2 loại lỗi:
Nếu gặp ZeroDivisionError (Tuyển thủ không chết mạng nào), in ra: [Tên tuyển thủ]: KDA Hoàn hảo (Perfect Game)!
Nếu gặp ValueError (Lỗi dữ liệu chữ), in ra: [Tên tuyển thủ]: Lỗi dữ liệu không hợp lệ!
Sử dụng từ khóa continue (hoặc cấu trúc code hợp lý) để hệ thống không bị sập và vẫn tính toán tiếp cho các tuyển thủ phía sau. """


# Dữ liệu thống kê: (Tên tuyển thủ, Kills, Deaths, Assists)
data = [
    ("Faker", "10", "2", "8"),      # Tuyển thủ 1: Dữ liệu bình thường
    ("ShowMaker", "15", "0", "10"), # Tuyển thủ 2: Không chết mạng nào (Deaths = 0)
    ("Chovy", "12", "ba", "5")      # Tuyển thủ 3: Lỗi API trả về chữ 'ba' thay vì số 3
]


def calculate_kda(kills: int, deaths: int, assists: int):
    return (kills + assists) / deaths


def display_player(player_stats):
    print("--- BẢNG XẾP HẠNG KDA ---")
    for player in player_stats:
        name = player[0]

        try:
            kills = int(player[1])
            deaths = int(player[2])
            assists = int(player[3])
            kda = calculate_kda(kills, deaths, assists)
            print("Tuyển thủ", name, "có chỉ số KDA là:", kda)
        except ZeroDivisionError:
            print(f"Tuyển thủ {name}: KDA hoàn hảo (Perfect Game)")
        except ValueError:
            print(f"Tuyển thủ {name}: Lỗi dữ liệu không hợp lệ")

display_player(data)