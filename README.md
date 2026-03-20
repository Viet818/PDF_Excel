# 📄 PDF Table Extractor to Excel

Ứng dụng giúp bạn trích xuất dữ liệu bảng từ file PDF và xuất ra định dạng Excel một cách nhanh chóng và chính xác.

## ✨ Tính năng

-   **Giao diện hiện đại**: Thiết kế với phong cách chuyên nghiệp, dễ sử dụng.
-   **Trích xuất tự động**: Tự động nhận diện bảng trên từng trang của file PDF.
-   **Hỗ trợ đa bảng**: Trích xuất tất cả các bảng tìm thấy vào các sheet riêng biệt trong Excel.
-   **Xem trước dữ liệu**: Hiển thị dữ liệu trích xuất dưới dạng DataFrame để kiểm tra trước khi tải.
-   **Xuất Excel nhanh**: Tải xuống toàn bộ dữ liệu chỉ với một cú nhấp chuột.

## 🚀 Hướng dẫn cài đặt

1.  Cài đặt Python (nếu chưa có).
2.  Cài đặt các thư viện cần thiết:
    ```bash
    pip install -r requirements.txt
    ```

## 💻 Cách sử dụng

1.  Mở terminal tại thư mục chứa dự án.
2.  Chạy lệnh:
    ```bash
    streamlit run app.py
    ```
3.  Trình duyệt sẽ tự động mở ứng dụng tại địa chỉ `http://localhost:8501`.
4.  Tải lên file PDF và tận hưởng kết quả!

## 🛠️ Công nghệ sử dụng

-   [Streamlit](https://streamlit.io/) - Giao diện người dùng.
-   [pdfplumber](https://github.com/jsvine/pdfplumber) - Trích xuất dữ liệu PDF.
-   [Pandas](https://pandas.pydata.org/) - Xử lý dữ liệu.
-   [Openpyxl](https://openpyxl.readthedocs.io/) - Xuất file Excel.

---
Phát triển bởi Antigravity AI
