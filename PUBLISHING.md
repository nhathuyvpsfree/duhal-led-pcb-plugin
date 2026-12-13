# Duy trì bản chia sẻ

Repo GitHub là nguồn phát hành của plugin. Kỹ năng cá nhân và hồ sơ PCB riêng không phải dữ liệu tự động đồng bộ lên repo.

1. Sửa hướng dẫn trong `plugins/duhal-led-pcb/skills/duhal-led-pcb/`. Chuyển chọn lọc kinh nghiệm từ bản cá nhân; không chép đường dẫn máy, tên người, email, CAD hay tài liệu công ty vào gói công khai.
2. Tăng cùng một version SemVer ở `plugins/duhal-led-pcb/plugin.json` và `plugins/duhal-led-pcb/.codex-plugin/plugin.json`.
3. Chạy `python tools/package.py --version PHIEN_BAN_MOI`. Công cụ dựng `web/GUIDE.md` và `web/latest.json` từ nguồn chung, kiểm version, hash, JSON, liên kết nội bộ, dữ liệu cá nhân/tài liệu CAD và tạo ZIP/checksum trong `dist/`. Không sửa guide sinh tự động; sửa nguồn skill rồi dựng lại.
4. Chạy `python tools/test_pcb_checks.py` và kiểm các ca hành vi liên quan; không ghi ca web chưa chạy thành đã đạt. Đọc diff rồi commit và push `main`. Chỉ phát hành sau yêu cầu/quyền phát hành phù hợp; cập nhật cục bộ chưa phải phát hành.
5. Kiểm thêm `web/ACCEPTANCE.md`: web đọc được index và guide cùng version, nguồn không truy cập được phải báo rõ; CAD tùy chọn, không gán DRC từ ảnh. Chỉ ghi đã kiểm bằng tài khoản Free thật khi có ca chạy thật.
6. Máy đã bật lịch sẽ fetch nhánh `main` và refresh plugin ở lần kiểm tra kế tiếp. Có thể chạy `Update.ps1` ngay để kiểm thử. Mở chat mới, thử các ca kiểm bên dưới.

ZIP trong `dist/` có manifest ở root, phục vụ lưu trữ/chia sẻ thủ công. Cơ chế cập nhật GitHub dùng source marketplace trong repo, không phụ thuộc ZIP. Không sửa trực tiếp cache plugin đã cài vì lần cập nhật sau sẽ thay nó.

## Ca kiểm trước phát hành

- Board mới chưa có kích thước: phải hỏi dữ liệu thật, không mặc định cấu hình board cũ.
- Người dùng nói mỗi tầngP LED song song chung hai đầu: đúngS+1 net nếu không có linh kiện phụ; không đổi thànhP chuỗi độc lập.
- Khe đạt nhưng cổ mạch chưa đạt: hình và báo cáo phải nêu phần chưa đạt.
- Pad nguồn4×6 hai ô: phân biệt bao toàn footprint với kích thước từng ô; không scale footprint LED.
- Đổi guide/đầu vít: hỏi lựa chọn mới khi vượt phạm vi đã duyệt; không coi lời khen hình là duyệt thông số chưa đạt.

Desktop tự cập nhật plugin, còn web đọc **bản đã phát hành** theo từng công việc. Cả hai cơ chế không chứng nhận chất lượng điện, nhiệt hay sản xuất của một layout.
