# Lunglens

**Phát hiện vùng mờ phổi trên ảnh X-quang với YOLO** · Xử lý ảnh · CS406.R11

## Nhóm thực hiện

| STT | MSSV | Họ và tên |
| ---: | --- | --- |
| 1 | 23520004 | Đinh Lê Bình An |
| 2 | 23521436 | Bùi Ngọc Thiên Thanh |
| 3 | 23521579 | Nguyễn Thị Minh Tiến |

## Hướng dẫn sử dụng

**[Mở Lunglens](https://lunglens-cs406.streamlit.app/)** · [Xem video hướng dẫn](https://youtu.be/kJPHHYuDbko)

1. Dùng ảnh mẫu RSNA hoặc tải lên ảnh X-quang PNG/JPEG đã xóa thông tin cá nhân.
2. Chọn **Phương pháp xử lý** và điều chỉnh **Ngưỡng tin cậy** nếu cần.
3. Nhấn **Phân tích ảnh** để xem dự đoán của YOLO trong khung cam. Với ảnh mẫu, bật **Chồng khung Ground Truth** để đối chiếu với nhãn RSNA màu xanh lá.
4. Để so sánh, bật **So sánh hai phương pháp**, chọn phương pháp thứ hai và nhấn lại **Phân tích ảnh**. Với ảnh mẫu, chọn **Kết quả → Hai phương pháp** để xem hai ảnh cạnh nhau.

> Ứng dụng chỉ phục vụ học tập, không dùng để chẩn đoán y khoa.

## Chạy trên máy (Windows)

Cài Git và Python 3.11, sau đó mở PowerShell và chạy các lệnh sau.

```powershell
git clone https://github.com/BinhAnndapoet/CS406.git
Set-Location CS406
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run app.py
```

Mở [http://localhost:8501](http://localhost:8501) hoặc **Local URL** hiện trong terminal. Nhấn **Ctrl + C** để dừng.
