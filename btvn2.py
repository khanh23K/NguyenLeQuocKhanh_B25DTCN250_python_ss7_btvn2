transaction = " nguyEN vAn a | PYTHON-01 | 15000000 | paid "

transaction = transaction.strip()

parts = transaction.split("|")

student_name = parts[0].title().strip()
course_code = parts[1].strip()
amount_tr = parts[2].strip()
amount = int(amount_tr)
status = parts[3].upper().strip()

print( "Học viên:", student_name)
print("Khóa học:", course_code)
print("So tiên:", amount, "VND")
print( "Trạng thái:", status)
'''1. Chuỗi (string) trong Python là kiểu dữ liệu không thể thay đổi (immutable). Hàm .strip() không sửa chuỗi gốc mà tạo ra một chuỗi mới đã bỏ khoảng trắng. Vì vậy cần gán lại vào biến: transaction = transaction.strip().
2. Chuỗi đang được phân tách bằng ký tự |, không phải dấu -. Mỗi dữ liệu như tên, mã khóa học, tiền và trạng thái được ngăn cách bởi dấu này.
3. Dùng split("-") sẽ tách chuỗi theo dấu -, nhưng dữ liệu chính không được ngăn cách bằng ký tự đó. Dấu - chỉ xuất hiện bên trong mã khóa học PYTHON-01.
4. Kết quả sẽ thành hai phần như: ["nguyEN vAn a | PYTHON", "01 | 15000000 | paid"]. Tên và mã khóa học bị dính vào nhau, còn các phần khác không đủ vị trí nên truy cập parts[2], parts[3] sẽ lỗi.
5. Sau khi tách bằng |, các phần tử vẫn còn khoảng trắng ở đầu hoặc cuối. Nếu không dùng .strip(), dữ liệu như tên hoặc trạng thái sẽ chứa khoảng trắng thừa làm kết quả hiển thị không đúng.
6. amount hiện là dữ liệu dạng chuỗi nên không thể thực hiện định dạng số hoặc tính toán. Cần đổi sang int() hoặc float() để thêm dấu phân cách tiền hoặc xử lý phép toán.'''