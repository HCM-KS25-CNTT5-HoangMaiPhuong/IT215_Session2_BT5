from fastapi import FastAPI

app = FastAPI(title="Hệ thống Quản lý Khóa học")

"""
===================================================================
PHẦN 1: THIẾT KẾ KIẾN TRÚC ROUTING (CHỦ ĐỀ: QUẢN LÝ KHÓA HỌC)
===================================================================
1. Chủ đề API đã chọn: Quản lý khóa học.
2. Danh sách các endpoint dự kiến:

| Method | Endpoint              | Mục đích                                      |
|--------|-----------------------|-----------------------------------------------|
| GET    | /courses              | Lấy danh sách toàn bộ khóa học                |
| GET    | /courses/detail       | Xem thông tin chi tiết của một khóa học       |
| POST   | /courses              | Thêm một khóa học mới vào hệ thống            |
| PUT    | /courses/update       | Cập nhật thông tin khóa học hiện có           |
| DELETE | /courses/delete       | Xóa một khóa học khỏi hệ thống                |
| GET    | /courses/statistics   | Xem thống kê tổng quan (số lượng, doanh thu)  |
| GET    | /courses/popular      | [Mở rộng] Xem các khóa học được đăng ký nhiều |
| GET    | /courses/upcoming     | [Mở rộng] Danh sách khóa học sắp khai giảng   |

Lưu ý: Theo yêu cầu của bài toán, các endpoint hiện tại chưa dùng 
Path Parameter, Query Parameter hay Request Body.
===================================================================
"""

# --- 6 ENDPOINT CHÍNH ---


@app.get("/courses")
def get_all_courses():
    return {"message": "Danh sách tất cả các khóa học", "data": []}


@app.get("/courses/detail")
def get_course_detail():
    return {"message": "Chi tiết khóa học", "data": {}}


@app.post("/courses")
def create_course():
    return {"message": "Thêm khóa học mới thành công"}


@app.put("/courses/update")
def update_course():
    return {"message": "Cập nhật thông tin khóa học thành công"}


@app.delete("/courses/delete")
def delete_course():
    return {"message": "Xóa khóa học thành công"}


@app.get("/courses/statistics")
def get_course_statistics():
    return {"message": "Thống kê tình trạng các khóa học", "total_courses": 15}


# --- 2 ENDPOINT MỞ RỘNG (SÁNG TẠO THÊM) ---


@app.get("/courses/popular")
def get_popular_courses():
    return {"message": "Danh sách các khóa học thịnh hành nhất", "data": []}


@app.get("/courses/upcoming")
def get_upcoming_courses():
    return {"message": "Danh sách khóa học sắp khai giảng trong tháng này", "data": []}
