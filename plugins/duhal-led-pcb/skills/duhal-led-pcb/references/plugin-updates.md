# Cài, cập nhật và chọn nguồn hướng dẫn

Plugin `duhal-led-pcb` được phát hành từ GitHub marketplace `duhal-pcb`. Desktop và web dùng chung SKILL.md cùng tài liệu kỹ thuật; khác ở quyền công cụ, bằng chứng kiểm và cách lấy phiên bản. Repo không chứa CAD, TC-27 hay phần mềm AutoCAD.

## Desktop

Trên Windows, chạy `scripts/Install.ps1 -AutoUpdate` một lần trên từng máy để bật tác vụ cập nhật lúc đăng nhập và hằng ngày. `scripts/Update.ps1` lấy Git marketplace mới rồi refresh plugin; mở chat mới/làm mới kỹ năng sau đó. `scripts/Remove-AutoUpdate.ps1` chỉ tắt lịch. Cài qua giao diện không tự bật tác vụ Windows. Không cài trùng skill cùng tên mà chưa kiểm nguồn được dùng.

Nút làm mới danh sách không phải bằng chứng đã lấy commit Git mới. Bản đang nạp trong chat cũ có thể giữ hướng dẫn trước cập nhật. Muốn kiểm nguồn hiện hành, dùng kết quả cập nhật và metadata plugin thật; không tự gán version từ lời nhắc hoặc tên file.

## Web

Không cần chạy bộ cài hay nhập plugin ZIP để dùng quy trình đọc hướng dẫn theo từng việc. Người dùng dán câu lệnh ở `https://github.com/nhathuyvpsfree/duhal-led-pcb-plugin/blob/main/web/START.md` vào chat có khả năng truy cập web, rồi gửi ảnh/thông số và CAD tùy chọn.

Mở `https://raw.githubusercontent.com/nhathuyvpsfree/duhal-led-pcb-plugin/main/web/latest.json` kèm tham số `pcb_check` mới cho mỗi lần kiểm, đọc guide bằng cùng commit đã xác minh hoặc URL guide kèm tham số mới, đối chiếu version và áp dụng [chế độ web](web-mode.md). Nếu thiếu truy cập mạng, đọc chưa đủ hoặc nguồn bất nhất, báo rõ và hỏi trước khi dùng bản cũ/kiến thức chung. Cơ chế này không cập nhật plugin web trong nền, không tự thay ngữ cảnh chat cũ và không cấp thêm hạn mức/công cụ.

## Duy trì nguồn công khai

Người duy trì sửa nguồn trong `plugins/duhal-led-pcb/skills/duhal-led-pcb/`, tăng version cả hai manifest rồi chạy `python tools/package.py --version <x.y.z>`. Công cụ dựng guide web và JSON có checksum từ chính nguồn đó, kiểm và đóng ZIP. Commit đồng thời nguồn Desktop, guide và metadata web lên nhánh main. Sửa skill riêng trên máy không tự phát hành. Không đưa bản vẽ, tài liệu nội bộ hoặc thông tin tài khoản lên repo công khai.
