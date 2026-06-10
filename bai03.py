'''
Phân tích và thiết kế giải pháp
1. Phân tích Input / Output của các Hàm
Nhóm Hàm Phụ Trợ (Helper Functions)
Hàm validate_score(score_input)

Input: Chuỗi ký tự nhập vào từ bàn phím (str).

Output: Trả về số thực (float) từ 0.0 đến 10.0 nếu hợp lệ. Trả về giá trị trống (None) nếu người dùng nhập chữ hoặc số ngoài phạm vi.

Hàm find_student_by_id(student_list, student_id)

Input: Danh sách học viên (list) và chuỗi mã học viên cần tìm (str).

Output: Trả về toàn bộ gói dữ liệu (dict) của học viên đó nếu tìm thấy để chỉnh sửa trực tiếp. Trả về giá trị trống (None) nếu không tồn tại mã trong hệ thống.

Hàm get_rank(average_score)

Input: Số thực chỉ điểm trung bình (float).

Output: Chuỗi ký tự xếp loại tương ứng (str): "Giỏi", "Khá", "Trung bình", "Yếu".

Nhóm Hàm Chức Năng Chính (Main Features)
Hàm display_menu()

Input: Không có tham số đầu vào.

Output: Không trả về dữ liệu (None), chỉ thực hiện in giao diện bảng chọn ra console.

Hàm display_students(student_list)

Input: Danh sách học viên (list).

Output: Không trả về dữ liệu (None), duyệt danh sách để in thông tin dạng bảng hoặc báo trống.

Hàm add_student(student_list)

Input: Danh sách học viên (list).

Output: Không trả về dữ liệu (None), trực tiếp kiểm tra bẫy dữ liệu (trống tên, trùng mã, sai điểm) rồi thêm mới dữ liệu vào danh sách gốc.

Hàm update_score(student_list)

Input: Danh sách học viên (list).

Output: Không trả về dữ liệu (None), gọi hàm tìm kiếm và ghi đè giá trị điểm mới sau khi kiểm tra tính hợp lệ.

Hàm evaluate_students(student_list)

Input: Danh sách học viên (list).

Output: Không trả về dữ liệu (None), thực hiện tính toán cơ bản và hiển thị kết quả xếp loại.

'''


students = [
    {
        "student_id": "RA001",
        "name": "Nguyễn Văn A",
        "math_score": 8.5,
        "english_score": 7.0
    },
    {
        "student_id": "RA002",
        "name": "Trần Thị B",
        "math_score": 9.0,
        "english_score": 9.5
    }
]

def validate_score(score_input):
    try:
        score = float(score_input)
        if 0 <= score <= 10:
            return score
        else:
            return None
    except ValueError:
        return None

def find_student_by_id(student_list, student_id):
    for student in student_list:
        if student["student_id"] == student_id:
            return student
    return None

def get_rank(average_score):
    if average_score >= 8.0:
        return "Giỏi"
    elif average_score >= 6.5:
        return "Khá"
    elif average_score >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"

def display_menu():
    print("\n===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI ACADEMY =====")
    print("1. Hiển thị danh sách học viên")
    print("2. Thêm học viên mới")
    print("3. Cập nhật điểm thi theo mã học viên")
    print("4. Đánh giá học lực của toàn bộ học viên")
    print("5. Thoát chương trình")

def display_students(student_list):
    print("\n--- DANH SÁCH HỌC VIÊN ---")
    if not student_list:
        print("Danh sách học viên hiện đang trống.")
        return
        
    for index, student in enumerate(student_list, start=1):
        print(f"{index}. Mã: {student['student_id']} | Tên: {student['name']} | "
              f"Toán: {student['math_score']} | Anh: {student['english_score']}")

def add_student(student_list):
    print("\n--- THÊM HỌC VIÊN MỚI ---")
    
    while True:
        student_id_input = input("Nhập Mã học viên: ").strip().upper()
        if not student_id_input:
            print("Mã học viên không được để trống!")
            continue
        
        if find_student_by_id(student_list, student_id_input) is not None:
            print("Mã học viên đã tồn tại, vui lòng nhập mã khác!")
        else:
            break

    while True:
        name_input = input("Nhập Tên học viên: ").strip()
        if not name_input:
            print("Tên học viên không được để trống hoặc chỉ chứa khoảng trắng!")
        else:
            name_formatted = name_input.title()
            break

    while True:
        math_input = input("Nhập Điểm Toán (0-10): ")
        math_score = validate_score(math_input)
        if math_score is not None:
            break
        print("Điểm không hợp lệ, phải là số từ 0 đến 10. Vui lòng nhập lại!")

    while True:
        english_input = input("Nhập Điểm Tiếng Anh (0-10): ")
        english_score = validate_score(english_input)
        if english_score is not None:
            break
        print("Điểm không hợp lệ, phải là số từ 0 đến 10. Vui lòng nhập lại!")

    new_student = {
        "student_id": student_id_input,
        "name": name_formatted,
        "math_score": math_score,
        "english_score": english_score
    }
    student_list.append(new_student)
    print("-> Thêm học viên thành công!")

def update_score(student_list):
    print("\n--- CẬP NHẬT ĐIỂM THI ---")
    student_id_input = input("Nhập mã học viên cần cập nhật: ").strip().upper()
    
    student = find_student_by_id(student_list, student_id_input)
    if student is None:
        print(f"Không tìm thấy học viên mang mã [{student_id_input}]!")
        return

    print(f"Tìm thấy học viên: {student['name']} (Mã: {student['student_id']})")
    
    while True:
        math_input = input("Nhập điểm Toán mới (0-10): ")
        new_math = validate_score(math_input)
        if new_math is not None:
            student["math_score"] = new_math
            break
        print("Điểm không hợp lệ, phải là số từ 0 đến 10. Vui lòng nhập lại!")

    while True:
        english_input = input("Nhập điểm Tiếng Anh mới (0-10): ")
        new_english = validate_score(english_input)
        if new_english is not None:
            student["english_score"] = new_english
            break
        print("Điểm không hợp lệ, phải là số từ 0 đến 10. Vui lòng nhập lại!")

    print("-> Cập nhật điểm thi thành công!")

def evaluate_students(student_list):
    print("\n--- ĐÁNH GIÁ HỌC LỰC HỌC VIÊN ---")
    if not student_list:
        print("Danh sách học viên trống, không thể đánh giá học lực.")
        return

    for student in student_list:
        avg_score = (student["math_score"] + student["english_score"]) / 2
        rank = get_rank(avg_score)
        print(f"Mã: {student['student_id']} | Tên: {student['name']} | "
              f"ĐTB: {avg_score:.2f} | Xếp loại: {rank}")


while True:
    display_menu()
    choice = input("Nhập lựa chọn của bạn (1-5): ").strip()
    
    if choice == "1":
        display_students(students)
    elif choice == "2":
        add_student(students)
    elif choice == "3":
        update_score(students)
    elif choice == "4":
        evaluate_students(students)
    elif choice == "5":
        print("\nCảm ơn bạn đã sử dụng hệ thống quản lý điểm của Rikkei Academy!")
        break
    else:
        print("Lựa chọn không hợp lệ, vui lòng chọn lại từ 1 đến 5!")