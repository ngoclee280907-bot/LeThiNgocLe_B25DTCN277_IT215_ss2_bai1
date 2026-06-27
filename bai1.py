# PHÂN TÍCH LỖI
# câu 1: Trace: GET /getStudents -> get_students() -> return dữ liệu cho client
# câu 2: Trả về string làm frontend nhận chuỗi thay vì JSON array
# câu 3: Tên endpoint có động từ "get", nên đổi thành /students theo RESTful

# SỬA LỖI
from fastapi import FastAPI
app = FastAPI()
students = ["An", "Binh", "Cuong"]
@app.get("/students")
def get_students():
    return students