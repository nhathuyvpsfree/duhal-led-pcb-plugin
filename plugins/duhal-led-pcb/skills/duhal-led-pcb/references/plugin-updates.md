# Cài và cập nhật plugin

Gói được phân phối qua GitHub marketplace `duhal-pcb`, plugin `duhal-led-pcb`. Xem README trong kho `https://github.com/nhathuyvpsfree/duhal-led-pcb-plugin` để cài đúng phiên bản.

Nút làm mới kỹ năng/công cụ đọc lại dữ liệu khả dụng; không tự chứng minh đã tải commit mới từ GitHub. Cập nhật nguồn marketplace và plugin trước, rồi mở chat mới hoặc làm mới kỹ năng trong Codex Desktop.

Trên Windows, bộ cài `scripts/Install.ps1 -AutoUpdate` đăng ký cập nhật mỗi ngày và lúc người dùng đăng nhập. Tác vụ chạy giới hạn trong tài khoản người dùng, không cần mật khẩu, không khởi động lại Codex. `scripts/Update.ps1` chạy cập nhật ngay; `scripts/Remove-AutoUpdate.ps1` chỉ tắt lịch cập nhật. Phải chạy bộ cài một lần trên từng máy; cài plugin từ giao diện không tự bật tác vụ Windows.

Gói này là hướng dẫn, không kèm MCP hay phần mềm CAD. Khi thiếu CAD, footprint hoặc TC-27, hỏi người dùng cung cấp. Không lấy đường dẫn/thông số dự án của một người làm mặc định cho người khác.

Sửa skill cục bộ không tự phát hành lên GitHub. Chỉ người duy trì phát hành bản mới sau khi kiểm và tăng version; không tự tải bản vẽ, tài liệu nội bộ hoặc thông tin tài khoản lên repo công khai.
