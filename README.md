# DUHAL PCB LED — plugin cho Codex Desktop

Plugin chia sẻ kỹ năng thiết kế mới hoặc sửa PCB LED: hỏi thông tin còn thiếu, đọc CAD, xác nhận cách mắc, bố trí LED, đi TOP rộng ôm pad và kiểm riêng khe cách điện/cổ mạch.

Đây là bộ hướng dẫn thực hiện công việc bằng các công cụ có trên máy người dùng. Gói không chứa AutoCAD, MCP server, bản vẽ sản xuất, tài liệu TC-27 nội bộ hoặc thư viện footprint DWG. Khi vẽ, người dùng cung cấp CAD, footprint, driver và tiêu chuẩn của dự án. Kiểm CAD không thay thử nghiệm điện/nhiệt/quang hay phê duyệt sản xuất.

## Cài trên Windows và bật tự cập nhật

1. Cài hoặc cập nhật Codex Desktop. Nếu chưa có Git và bộ cài không tìm được Git đi kèm Codex, cài Git for Windows.
2. [Tải mã nguồn ZIP](https://github.com/nhathuyvpsfree/duhal-led-pcb-plugin/archive/refs/heads/main.zip), giải nén. Mở PowerShell tại thư mục có README này.
3. Chạy:

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\scripts\Install.ps1 -AutoUpdate
```

Bộ cài thêm GitHub marketplace `duhal-pcb`, cài plugin `duhal-led-pcb`, rồi đăng ký tác vụ cập nhật **mỗi ngày lúc09:00 theo giờ máy và khi đăng nhập Windows**. Tác vụ dùng tài khoản hiện tại, quyền hạn thường, không cần mật khẩu; chạy khi người dùng đăng nhập. Máy cần có mạng. Không có thao tác xóa bản vẽ hoặc khởi động lại Codex.

Mỗi người cần chạy bộ cài một lần trên máy mình. Cài plugin chỉ qua giao diện không tự bật lịch Windows. Nếu chỉ muốn cài và tự cập nhật bằng tay, bỏ tham số `-AutoUpdate`. Máy có chính sách chặn Task Scheduler vẫn có thể cài plugin; cần nhờ quản trị bật tác vụ hoặc dùng lệnh cập nhật thủ công.

Nếu bộ cài không tìm được CLI của Codex Desktop, truyền đường dẫn executable đã cài bằng `-CodexPath`. Không cần đăng nhập chung GitHub hay chung workspace để tải kho công khai này.

Sau khi cài, mở chat Codex mới, chọn **DUHAL PCB LED / duhal-led-pcb** trong danh sách kỹ năng và thử:

> Dùng $duhal-led-pcb để sửa board LED có sẵn. Hãy đọc CAD rồi hỏi các thông tin cần thiết trước khi vẽ. Tôi sẽ cung cấp footprint, cách mắc, driver và các khoảng cách cần giữ.

## Cập nhật ngay

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\scripts\Update.ps1
```

Hoặc dùng bản updater đã lưu trên máy:

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File "$env:LOCALAPPDATA\DUHAL\LedPcbPlugin\scripts\Update.ps1"
```

Updater thực hiện hai bước bằng CLI chính thức: lấy nguồn Git mới rồi cài lại/refresh plugin từ nguồn đó:

```text
codex plugin marketplace upgrade duhal-pcb --json
codex plugin add duhal-led-pcb@duhal-pcb --json
```

Kết quả gần nhất lưu tại `%LOCALAPPDATA%\DUHAL\LedPcbPlugin\update-status.json`. Lỗi tải không được báo thành thành công; khi lỗi mạng hoặc bản phát hành không hợp lệ, kiểm trạng thái và dùng bản đang có, không gỡ plugin để thử lại. Updater cập nhật plugin/kỹ năng; muốn thay đổi lịch hoặc bản thân các script updater thì chạy lại bộ cài mới.

## “Làm mới công cụ/kỹ năng” có tải bản GitHub mới không?

Đừng coi thao tác làm mới danh sách là bằng chứng đã cập nhật nguồn Git. Cơ chế nạp lại kỹ năng đọc các file có sẵn trên máy; làm mới công cụ MCP lại là cơ chế khác. Gói này chủ động chạy hai lệnh cập nhật ở trên. Sau đó mở chat mới hoặc làm mới kỹ năng trong Codex Desktop để dùng nội dung đã cài. Chat cũ có thể vẫn giữ hướng dẫn đã nạp trước đó.

Tham khảo [đóng gói plugin](https://developers.openai.com/plugins/build/plugins), [kỹ năng](https://learn.chatgpt.com/docs/build-skills) và [nạp lại kỹ năng trong app-server](https://learn.chatgpt.com/docs/app-server).

## Tắt lịch tự cập nhật

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\scripts\Remove-AutoUpdate.ps1
```

Lệnh chỉ bỏ tác vụ cập nhật của người dùng hiện tại. Muốn gỡ plugin, dùng mục Plugins trong Codex hoặc `codex plugin remove duhal-led-pcb@duhal-pcb`.

## Cách dùng trong thiết kế

- Nêu rõ board mới hay sửa CAD có sẵn, kích thước/biên/lỗ, chip và footprint, cách mắc, driver, vật liệu và các giới hạn cần giữ.
- Plugin hỏi phần còn thiếu; không mặc định số P/S, bán kính vòng, chiều dày đồng hoặc kích thước vít từ board mẫu.
- TOP được thể hiện bằng đường bao đỏ không tô đặc; đồng thực phải đủ rộng, ôm đúng A/K và không xuyên LED.
- Bản chỉ đạt khe nhưng chưa đạt cổ mạch vẫn phải ghi chưa đạt. Thay đổi khó ảnh hưởng bố trí/tiêu chuẩn cần hỏi chủ dự án trước.

## Duy trì và phát hành

Nguồn kỹ năng công khai nằm trong `plugins/duhal-led-pcb/skills/duhal-led-pcb/`. Xem [PUBLISHING.md](PUBLISHING.md). Sửa skill riêng trên máy không tự đẩy lên GitHub. Người duy trì cập nhật bản công khai, kiểm tra, tăng version và push nhánh `main`; máy đã bật tự cập nhật sẽ nhận bản phát hành đó vào lần kiểm tra kế tiếp.

Đã kiểm cơ chế cài và nâng phiên bản bằng Codex CLI0.177.4 trong môi trường tách biệt. Máy khác có thể cần nâng Codex nếu CLI chưa có các lệnh plugin. Kho công khai này không phải một mục đã được xét duyệt trong danh mục plugin công cộng của OpenAI.
