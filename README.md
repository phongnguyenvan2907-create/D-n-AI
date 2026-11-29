# AI Vision – Nhận diện và đếm đối tượng

Ứng dụng Streamlit chuyển từ notebook Colab `Du_An_AI(2).ipynb`.

## Chạy trên Streamlit Community Cloud

1. Tạo một GitHub repository (nên để Public nếu dùng gói Community Cloud cơ bản).
2. Tải `streamlit_app.py` và `requirements.txt` lên thư mục gốc repository.
3. Mở https://share.streamlit.io/ và đăng nhập bằng GitHub.
4. Chọn **Create app**, chọn repository, branch `main`, file `streamlit_app.py`.
5. Nhấn **Deploy**. Sau khi chạy thành công, ứng dụng có URL riêng dạng `*.streamlit.app`.

Mô hình `yolov8n.pt` được tải tự động lần chạy đầu tiên. Ứng dụng này sử dụng mô hình YOLOv8n pretrained như phần fallback trong notebook; notebook được cung cấp không chứa file trọng số custom đã huấn luyện và cũng không có phần định nghĩa biến `app` trước lệnh `app.launch()`.
