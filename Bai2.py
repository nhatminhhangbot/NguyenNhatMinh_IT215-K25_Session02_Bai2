"""
1. Endpoint hiện tại trong source code: /student
2. Lỗi 404 khi gọi GET /students: Do hệ thống chỉ mới định nghĩa đường dẫn /student (số ít), chưa cấu hình đường dẫn /students (số nhiều)
3. Tên endpoint /student chưa phù hợp: Theo chuẩn RESTful API, khi lấy một danh sách đối tượng thì endpoint phải sử dụng danh từ số nhiều (/students).
4. Dòng return students[0] chưa đúng: Lệnh này chỉ lấy ra phần tử đầu tiên tại vị trí số 0 (sinh viên "An"), không trả về toàn bộ mảng danh sách.
5. Đường dẫn API đúng theo yêu cầu: GET /students.
"""

from fastapi import FastAPI
app = FastAPI()

students = [
    {"id": 1, "name": "An"},
    {"id": 2, "name": "Binh"},
    {"id": 3, "name": "Cuong"},
]


@app.get("/students")
def get_students():
    return students
