# Trace luồng xử lý khi gọi /getStudents:
# 1. Client gửi yêu cầu GET /getStudents
# 2. FastAPI tìm route @app.get("/getStudents")
# 3. Hàm get_students() được thực thi
# 4. Hàm trả về chuỗi: "Danh sach sinh vien: ['An', 'Binh', 'Cuong']"
# 5. FastAPI gửi chuỗi này về client dưới dạng JSON String

# Vì sao không nên trả về String:
# - API REST nên trả về dữ liệu JSON để frontend dễ xử lý.
# - String chỉ là văn bản, frontend không thể duyệt từng phần tử.
# - Trả về list hoặc dict sẽ được FastAPI tự động chuyển thành JSON.

# Lỗi trong thiết kế REST Endpoint:
# - Endpoint sử dụng động từ: /getStudents.
# - Theo REST nên dùng danh từ số nhiều: /students.
# - Không nên dùng CamelCase trong URL.
# - HTTP GET đã thể hiện hành động lấy dữ liệu nên không cần tiền tố "get".
# Sua loi:


from fastapi import FastAPI
app = FastAPI()
students = ["An", "Binh", "Cuong"]
@app.get("/students")
def get_students():
    return students