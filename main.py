'''
1. Input của bài toán là gì?
    Danh sách sinh viên students
    Mỗi sinh viên gồm các thuộc tính:
    id
    name
    status (trạng thái học)
2. Output mong muốn là gì?
    Danh sách sinh viên đang học
    Dữ liệu trả về dạng JSON, ví dụ:
    {
    "message": "Danh sách sinh viên đang học",
    "data": [
        {"id": 1, "name": "An", "status": "active"}
    ]
    }
3. Điều kiện nào dùng để xác định sinh viên đang học?
    Sinh viên được xem là đang học khi:
    status == "active"
4. Các bước xử lý API GET /students/active
    Nhận request GET /students/active
    Truy cập danh sách students
    Lọc các sinh viên có status == "active"
    Kiểm tra danh sách sau lọc:
    Nếu rỗng → trả message “Không có sinh viên đang học”
    Nếu có dữ liệu → trả danh sách sinh viên active
    Trả kết quả dạng JSON về client
'''


from fastapi import FastAPI

app = FastAPI()
students = [
    {"id": 1, "name": "An", "status": "active"},
    {"id": 2, "name": "Binh", "status": "inactive"},
    {"id": 3, "name": "Cuong", "status": "active"},
    {"id": 4, "name": "Dung", "status": "pending"}
]

@app.get("/students")
def get_students():
    active_std = [ std for std in students if std["status"] =="active" ]
    if not active_std:
        return { "message": "Không có sinh viên đang học", "data": [] }
    return { "message": "Danh sach sinh viên đang học", "data": active_std }