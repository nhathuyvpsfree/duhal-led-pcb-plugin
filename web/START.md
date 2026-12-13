# Câu lệnh dùng DUHAL PCB LED trên web

Chép nguyên khối dưới đây vào một chat có công cụ truy cập web, sau đó gửi ảnh/thông số board. Dùng lại ở đầu mỗi công việc mới hoặc khi muốn kiểm bản hướng dẫn đã cập nhật. Không cần cài plugin ZIP cho cách dùng này.

```text
Dùng quy trình DUHAL PCB LED ở chế độ WEB để hỗ trợ tôi phân tích hoặc thiết kế PCB LED.

Trước khi phân tích, hãy mở và đọc nội dung thật của:
https://raw.githubusercontent.com/nhathuyvpsfree/duhal-led-pcb-plugin/main/web/latest.json

Hãy tự tạo một mã kiểm mới cho mỗi lần lấy nguồn và thêm `?pcb_check=<mã mới>` vào URL thực ở trên; không gửi nguyên placeholder và không dùng lại mã mẫu cố định. Cách này giảm nguy cơ công cụ web trả bản cũ từ cache. Nếu có công cụ lấy SHA nhánh main, đọc toàn bộ hướng dẫn từ cùng commit đó; nếu không có, không tự gán SHA hoặc ép đăng nhập.

Lấy version và guide_url trong JSON, mở và đọc đầy đủ hướng dẫn tại guide_url (hoặc guide_page_url nếu raw bị chặn), đối chiếu phiên bản giữa hai tài liệu rồi kiểm lại JSON bằng một mã kiểm mới khác trước khi bắt đầu. Nếu chưa có commit, URL guide và tài liệu bổ sung cũng cần mã kiểm mới. Nếu đọc thêm tài liệu kỹ thuật được liên kết, dùng đúng nguồn của bộ hướng dẫn. Báo phiên bản và liên kết đã đọc; chỉ nhận đã kiểm SHA-256 nếu có công cụ kiểm byte gốc thật.

Nếu raw không mở được, thử bản JSON tại:
https://github.com/nhathuyvpsfree/duhal-led-pcb-plugin/blob/main/web/latest.json
Nếu vẫn không đọc đủ được, phiên bản bất nhất hoặc không có công cụ web, hãy báo rõ và hỏi tôi gửi hướng dẫn hoặc cho phép dùng kiến thức chung; đừng nhận đang dùng bản mới nhất.

Mặc định trả lời bằng bảng Markdown rõ ràng, không tự chèn ảnh sản phẩm trên mạng làm hình board của tôi. Khi tính net, ghi các nút chung và kiểm phép đếm; khi tổng hợp lỗi, tách mức bắt buộc, mục tiêu ưu tiên và chưa kiểm, không đếm lại cùng một vị trí/đại lượng.

Tôi có thể gửi ảnh và thông số; DWG/DXF là tùy chọn. Hãy hỏi phần đầu vào còn thiếu, xác nhận cách mắc LED và các giới hạn trước khi vẽ. Phân biệt số đo CAD với ước lượng từ ảnh; không tự nhận đã kiểm DRC, sửa DWG hay điều khiển máy tôi nếu không có công cụ thực hiện. Xuất hình xem trước khi có công cụ; đánh dấu các chỗ chưa đạt hoặc chưa kiểm, không tự hạ tiêu chuẩn để hoàn tất bản vẽ.
```

Đây là đọc tài liệu theo từng công việc, không phải cài/cập nhật plugin web trong nền. Bộ nhớ đệm, truy cập mạng và hạn mức/công cụ của tài khoản có thể ảnh hưởng kết quả. [Hướng dẫn hiện hành](GUIDE.md) và [metadata phiên bản](latest.json) được sinh từ nguồn chung với Desktop.
