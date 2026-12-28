# Đánh giá trải nghiệm học tập của bản tiếng Trung lần thứ hai

Chúng tôi đọc từng chương dưới góc nhìn của quản trị viên mới triển khai, nhân viên tiếp quản công việc và người làm tự động hóa. Họ có biết dùng tài khoản nào, chuẩn bị gì cho bước tiếp theo, phân biệt thành công với thất bại và khôi phục môi trường sau bài tập không?

## Các chương đã chỉnh sửa

| Chương | Vướng mắc | Cách kiểm tra sau sửa đổi |
|---|---|---|
| 1–2 | Có cần mô hình không? Vì sao tên phiên khác ảnh? | Sau khi đăng ký, tạo orders01, kiểm tra trạng thái chạy rồi mới quản lý phiên bản. |
| 3–4 | Lặp bước, cấp quyền trước khi thêm người, cần hai mục ngay lần đầu | Chuẩn bị Alice, Bob và Support. Kiểm tra cho phép, từ chối và tạm dừng liên kết trên một trang trước khi sắp xếp nhiều mục. |
| 7–8 | Không rõ hiệu quả của việc xóa thành viên, lấy lại quyền và giấu địa chỉ của toàn bộ nhóm | Nhóm người dùng tiếp xúc và phục hồi trước. Một địa chỉ khác hiển thị kiểm soát, xác minh phạm vi truy cập riêng lẻ. |
| 11–12, 14 | Đọc bảng cấu hình và giao diện và không biết làm thế nào để bắt đầu | Đọc tiêu đề đơn đặt hàng, ẩn và phục hồi các gợi ý hỗ trợ cùng một trang |
| 17 | Không có thiết bị kiểm tra được xác định, dễ dàng bỏ qua sự khác biệt giữa nhập và dán | Đánh giá nội dung thông thường, đánh dấu thử nghiệm và các tài khoản khác nhau trong khung bản thảo, kiểm tra các sự kiện và phục hồi sau khi kết thúc |
| 19 | Sao chép bộ chọn dễ sai. Một lần chạy đúng chưa loại trừ giá trị cố định. | Chạy A100, đổi sang B200 rồi thử Z999 không có kết quả. So sánh trang, biến cục bộ, đầu ra quy trình và đầu ra tự động hóa. |
| 20–21 | Các hoạt động của nhân viên và quản lý được kết hợp với các mô hình, nhưng không có thực tế. | Nhân viên đọc lệnh hiện tại trước, người quản lý kiểm tra gateway riêng. |
| 23 | Các tài liệu không được gắn trong các thùng cũ được nhắc đến cho đến khi được sao lưu | Các danh mục và tập tin trước khi được lưu trữ, sau khi được phục hồi, được kiểm tra bởi người thứ hai, thông tin lịch sử và nhiệm vụ |

## Các chương giữ bài tập cũ

- Chương 5, 6 đã được xác minh bằng cách chuyển đổi cửa hàng hoặc phiên xác minh nhân viên. Cần phải có nhiều tài khoản thực tế hoặc môi trường kiểm tra mạng địa phương.
- Chương 9, 10 sử dụng các vị truy cập khác nhau để kiểm soát dấu vết nước và replay. Chương 13 có ví dụ về các tiêu đề có thể thu hồi được.
- Chương 15, 16 phụ thuộc vào các thiết bị chứng nhận có sẵn và các xuất khẩu mạng thực tế, riêng biệt. Cung giữ cấu trúc kiểm tra theo giai đoạn thất bại và đường mạng.
- Chương 18 dùng hai tài khoản để xác minh cảnh báo. Chương 22 dùng hai nguồn xác minh chính xác để thông báo. Một mẫu trang không thể thay thế cho các bài tập này.
- Các phụ lục và các cụm từ giữ lại cấu trúc xem.

## Làm thế nào để ghi lại các vấn đề trong bài kiểm tra

Đề nghị người đọc tự làm Chương 3 rồi Chương 19. Mỗi lần cần trợ giúp, ghi lại mục, tài khoản, thông báo chính xác và kết quả mong đợi. Phân biệt hướng dẫn chưa rõ, thiếu điều kiện và kết quả khác sách.
