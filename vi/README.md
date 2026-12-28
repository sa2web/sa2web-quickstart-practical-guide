# Sa2web Hướng dẫn khởi đầu nhanh và thực hành, ấn bản thứ hai

Bắt đầu từ [Bài viết thứ hai](index.qmd), các hệ thống truy cập đặt hàng của khách hàng được sử dụng để học cách triển khai, ủy quyền, kiểm toán, tự động hóa và cộng tác với các đại lý AI.

## Thực hành theo sách

Đánh ra [Trang thực hành yêu cầu đặt hàng](labs/orders.html) và hỏi A100, B200 và Z999 lần lượt. Các trang chỉ sử dụng dữ liệu giả tạo, và bản thảo sẽ được xóa sạch. Nếu bạn cần sử dụng tài liệu Sa2web, AI agent hoặc chức năng cấu hình trang web, hãy nhấn [Đọc](index.qmd) để đặt trang vào một trang thử nghiệm có thể truy cập bởi hệ thống trình duyệt.

[Học cách đánh giá kinh nghiệm](REVIEW.md) ghi lại kết luận đánh giá từng chương và đề xuất thử nghiệm.

## Đọc đường

| Phần | Chương | Nhiệm vụ thực tế |
|---|---|---|
| Triển khai và truy cập | 1–7 | [Cài đặt Sa2web](chapters/01-install-deploy.qmd), kết nối Keeper, phân quyền tài khoản và không gian làm việc |
| Bảo vệ và tùy chỉnh | 8–13 | Bảo vệ URL, đặt hình mờ, [tìm bản ghi](chapters/10-record-replay.qmd), cấu hình MCP và tiện ích |
| Phát triển và xác thực | 14–15 | [Tra cứu API tập lệnh](chapters/14-script-api.qmd) và kiểm tra passkey |
| Mạng, dữ liệu và cộng tác | 16–18 | Kiểm tra proxy, [thử DLP](chapters/17-dlp.qmd), bật trò chuyện và thông báo |
| Tự động hóa và tác nhân | 19–22 | [Ghi quy trình](chapters/19-workflow.qmd), kết nối mô hình, dùng kho tri thức và [kiểm tra kết quả liên trang](chapters/22-webagents.qmd) |
| Vận hành và phụ lục | 23 và phụ lục | [Sao lưu, khôi phục và nâng cấp](chapters/23-operations.qmd), xử lý sự cố và tra thuật ngữ |

Nếu đã dùng bản đầu, kiểm tra thư mục cài đặt và cổng Keeper thực tế. Cài đặt mới mặc định dùng `6061`. Xem yêu cầu Linux amd64/arm64, macOS và Windows WSL2 ở Chương 1.

## Kiểm tra và biên dịch sách

Chạy lệnh sau trong `vi/`. Quarto ghi HTML, PDF, DOCX và EPUB vào `_book/`. PDF cần XeLaTeX, fvextra, Noto Sans và Noto Sans Mono.

```bash
bash scripts/render.sh
```

Chỉ tạo trang web mà có thể thực hiện `quarto render --to html` ・ Bước từ xây dựng và giữ lại các định dạng đã có, sau lệnh thêm `--no-clean` Nhìn xem sử dụng địa phương `quarto preview` .

## Nguồn tin

Các bản chụp chính thức và mới được chọn từ [Sa2web Tài liệu chính thức Trung Quốc](https://www.sa2web.com/docs/zh/) và được tổ chức lại theo các bước thực hành. Các hệ thống quản lý và trình duyệt có phạm vi xác minh mã nguồn được xem [Cải thiện hồ sơ](CHANGELOG.md). Các hình ảnh được lưu trữ tại `images/` và `images/v2/` và xây dựng không cần phải là kho nguồn tiếp cận.
