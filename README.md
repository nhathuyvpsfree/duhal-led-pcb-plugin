# DUHAL PCB LED — Desktop và web

Bộ hướng dẫn chung cho hai chế độ Desktop và web, thiết kế mới hoặc sửa PCB LED: hỏi thông tin còn thiếu, đọc CAD, xác nhận cách mắc, bố trí LED, đi TOP rộng ôm pad và kiểm riêng khe cách điện/cổ mạch.

Đây là bộ hướng dẫn thực hiện công việc bằng các công cụ có trên máy người dùng. Gói không chứa AutoCAD, MCP server, bản vẽ sản xuất, tài liệu TC-27 nội bộ hoặc thư viện footprint DWG. Khi vẽ, người dùng cung cấp CAD, footprint, driver và tiêu chuẩn của dự án. Kiểm CAD không thay thử nghiệm điện/nhiệt/quang hay phê duyệt sản xuất.

## Chọn cách sử dụng

| Chế độ | Đầu vào và công cụ | Cập nhật |
|---|---|---|
| Desktop | CAD/ảnh, công cụ đọc/ghi CAD hoặc Computer Use được cấp quyền | Bộ cài Windows và lịch cập nhật Git marketplace |
| Web | Ảnh, thông số; DXF/DWG tùy chọn và tùy công cụ đọc được | Câu lệnh yêu cầu đọc phiên bản GitHub trước mỗi công việc |

Chọn chế độ theo công cụ thực tế, không chỉ nhãn Plus/Free. Plugin không tự cài Computer Use, cấp quyền vào AutoCAD hoặc mở hạn mức tài khoản. Phân tích ảnh có thể bắt đầu khi chưa có CAD; kết luận DRC cần hình học và phép kiểm thật.

## Dùng trên ChatGPT web

Mở [câu lệnh dùng bản web](web/START.md), chép phần trong khối văn bản vào chat rồi gửi ảnh/thông số. CAD là tùy chọn. Chat cần có công cụ đọc web đang hoạt động; không cần cài script Windows hoặc nhập ZIP để dùng cách này.

Điểm kiểm phiên bản ổn định là [web/latest.json](web/latest.json), trỏ tới [hướng dẫn web](web/GUIDE.md) cùng version và SHA-256. Chat phải đọc nội dung thật, đối chiếu version và nêu nếu chưa kiểm được hash. Nếu không truy cập được hoặc nội dung không đầy đủ, phải báo rõ trước khi phân tích theo bản khác.

Đây là đọc nguồn theo từng công việc, không phải đồng bộ plugin web trong nền. Lần sau dùng lại câu lệnh để yêu cầu kiểm nguồn mới; chat cũ không tự được thay hướng dẫn. Việc đọc `main` vẫn có thể chịu bộ nhớ đệm của công cụ web, nên không bảo đảm cập nhật tức thời trong mọi tài khoản. Xem [mẫu tình huống kiểm](web/ACCEPTANCE.md).

## Cài trên Windows và bật tự cập nhật

1. Cài hoặc cập nhật Codex Desktop. Nếu chưa có Git và bộ cài không tìm được Git đi kèm Codex, cài Git for Windows.
2. [Tải mã nguồn ZIP](https://github.com/nhathuyvpsfree/duhal-led-pcb-plugin/archive/refs/heads/main.zip), giải nén. Mở PowerShell tại thư mục có README này.
3. Chạy:

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\scripts\Install.ps1 -AutoUpdate
```

Bộ cài thêm GitHub marketplace `duhal-pcb`, cài plugin `duhal-led-pcb`, rồi đăng ký tác vụ cập nhật **mỗi ngày lúc 09:00 theo giờ máy và khi đăng nhập Windows**. Tác vụ dùng tài khoản hiện tại, quyền hạn thường, không cần mật khẩu; chạy khi người dùng đăng nhập. Máy cần có mạng. Không có thao tác xóa bản vẽ hoặc khởi động lại Codex.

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

## Bản 1.2.1 bổ sung gì?

- Hỏi đúng phạm vi một PCB/module/kênh/cả đèn; giải quyết x2 và mâu thuẫn tên/nhãn/hình học.
- Thêm đầu vào cho DOB/driver tích hợp, chip5050, footprint cũ/phá block/lật, stencil và lớp cơ khí không đặt tên OUTLINE.
- Sửa cách đếm net, tách vi phạm bắt buộc khỏi mục tiêu ưu tiên và chưa kiểm; kèm công cụ số học có ca hồi quy.
- Khắc phục cache đã quan sát: thêm mã kiểm mới mỗi lần đọc nguồn, ưu tiên SHA commit nếu lấy được; không khẳng định tức thời khi chưa xác minh.
- Chế độ web không tự chèn ảnh sản phẩm bên ngoài; dùng bảng gọn và giữ phạm vi bằng chứng thật.

Các bản vẽ đã khảo sát được giữ riêng tại máy chủ dự án; repo chỉ nhận các nguyên tắc tổng quát. Xem [câu hỏi theo cấu trúc board](plugins/duhal-led-pcb/skills/duhal-led-pcb/references/board-variants.md).

## Duy trì và phát hành

Nguồn kỹ năng công khai nằm trong `plugins/duhal-led-pcb/skills/duhal-led-pcb/`. Xem [PUBLISHING.md](PUBLISHING.md). Sửa skill riêng trên máy không tự đẩy lên GitHub. Người duy trì cập nhật bản công khai, kiểm tra, tăng version và push nhánh `main`; máy đã bật tự cập nhật sẽ nhận bản phát hành đó vào lần kiểm tra kế tiếp.

Đã kiểm cơ chế cài và nâng phiên bản bằng Codex CLI 0.177.4 trong môi trường tách biệt. Máy khác có thể cần nâng Codex nếu CLI chưa có các lệnh plugin. Kho công khai này không phải một mục đã được xét duyệt trong danh mục plugin công cộng của OpenAI.
