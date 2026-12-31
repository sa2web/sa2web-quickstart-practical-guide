# Lịch sử sửa đổi

## Quyền truy cập tài nguyên của nhóm

- [Chương 7](chapters/07-users-permissions.qmd) cập nhật ảnh danh sách nhóm và trình bày các biểu tượng theo thứ tự mới gồm trang nội bộ, trang SaaS và không gian làm việc.
- [Chương 3](chapters/03-saas-browser.qmd), [Chương 5](chapters/05-multi-account.qmd), [Chương 6](chapters/06-inner-sites.qmd) và [phụ lục khắc phục sự cố](chapters/a-troubleshooting.qmd) dùng tên nút hiện tại trong các bước cấp, kiểm tra và thu hồi quyền.

## Quyền đăng nhập của Agent

- [Chương 7](chapters/07-users-permissions.qmd) Minh họa cách cấp, kiểm tra và thu hồi liên kết một lần, liên kết có thời hạn và liên kết thiết bị dài hạn cho ChatGPT Dot và Muse.
- [Chương 11](chapters/11-mcp.qmd) Cấu hình `SA2_LOGIN_URL` bằng liên kết đầy đủ, giữ thư mục thiết bị và xử lý lỗi đăng nhập.

## 2.0.0

- Chỉnh sửa 14 chương theo [đánh giá trải nghiệm học tập](REVIEW.md). Thêm trang thực hành tra cứu đơn hàng độc lập và ba ảnh chụp kết quả.

- Thêm chương 16–23, giữ đường dẫn của 15 chương đầu và bốn định dạng đầu ra của Quarto.
- Tách hướng dẫn cài đặt theo nền tảng. Cập nhật thông tin đăng nhập ban đầu, giấy phép, cổng và phiên bản trình duyệt. Thêm cách kiểm tra điểm gắn kết của container cũ và bài khôi phục trong môi trường cách ly.
- Dùng hệ thống đơn hàng để phân biệt người dùng, loại tài khoản và danh tính nghiệp vụ. Bổ sung sắp xếp mục chia sẻ, quyền từ nhiều nhóm, chia màn hình và phát lại theo tài nguyên.
- Thêm ví dụ về mạng cách ly, DLP, trò chuyện, quy trình, cổng AI, kho tri thức, kiểm duyệt thủ công và WebAgents. Cập nhật MCP bên ngoài, API tập lệnh và passkey.
- Dùng ảnh từ tài liệu chính thức, cập nhật bìa và lộ trình đọc, cải thiện ngắt dòng trong bảng và lệnh dài của PDF.

### Mức độ kiểm tra

- `sa_doc/docs/zh` sử dụng tài liệu tài liệu tại địa phương, dòng gốc phiên bản là `26ba073`.
- `sa_admin` dùng `2a23e49` làm cơ sở, kiểm tra các cổng mặc định của Machines.vue, truy cập các liên kết đến trang chủ của người dùng với WebAgents quyền, thời hạn tái phát CleanupUserSessionJob.
- `redom`  `ec0e19b` Đánh giá SplitViewPanel, ví dụ thử nghiệm màn hình phân chia và giao diện AI trang cho đường cột.

## 1.0.0

- Quarto Book được xây dựng.
- Các tài liệu chính thức của Trung Quốc Sa2web được tái cấu trúc theo 15 chương cốt lõi.
- Thêm các cấu trúc SVG, cấu hình HTML/PDF/DOCX/EPUB.
