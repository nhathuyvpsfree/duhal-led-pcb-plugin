# Chế độ web: phân tích PCB và hình xem trước

Dùng khi người dùng gửi ảnh/thông số hoặc file tải lên, không yêu cầu hay không có công cụ thao tác AutoCAD trên máy họ. Các quy tắc topology, footprint, TOP, khe và cơ khí trong SKILL.md vẫn áp dụng. Chế độ không gắn cứng với gói tài khoản.

## Đầu vào và phạm vi

- Bắt đầu bằng mục đích công việc, ảnh/outline có kích thước, chip/footprint, số LED và topology, driver, vật liệu, vùng quang học, yêu cầu khe/vít và loại kết quả. Hỏi phần còn thiếu theo bước đang làm; ảnh là đủ để bắt đầu nhận xét định tính.
- CAD là tùy chọn. Nếu có DWG/DXF, kiểm công cụ đọc thật trước. Chỉ có đường dẫn ổ đĩa trên máy người dùng chưa cho web truy cập file; cần tải file lên hoặc kết nối công cụ được hỗ trợ.
- Nếu không đọc được DWG, nói rõ và nhận DXF, PDF có kích thước hoặc ảnh chụp phần liên quan. Không tự đo kích thước gia công từ pixel; chỉ tính ước lượng từ ảnh có mốc chuẩn, ghi giả thiết/sai số và không dùng để kết luận DRC.
- Không mặc định board DDB, 24S, số vòng, số vít, chip, khe hay điện áp từ mẫu. Giữ dữ liệu riêng của từng người dùng; hướng dẫn công khai không chứa TC-27 hoặc thư viện footprint nội bộ.

## Nạp hướng dẫn mới trước mỗi công việc

Đã quan sát công cụ web trả index1.1.0 từ cache dù GitHub đã có bản mới. Không chỉ mở lại đúng URL cũ rồi nhận là đã cập nhật.

1. Tạo một mã kiểm mới cho lần lấy nguồn này (ví dụ thời điểm hiện tại kết hợp chuỗi ngẫu nhiên; không chứa dữ liệu board/tài khoản). Thêm tham số `pcb_check=<mã mới>` vào URL thực khi mở `https://raw.githubusercontent.com/nhathuyvpsfree/duhal-led-pcb-plugin/main/web/latest.json`. Phải thay placeholder bằng mã thật; không dùng lại mã mẫu cố định giữa các công việc. Nếu raw không đọc được, dùng `https://github.com/nhathuyvpsfree/duhal-led-pcb-plugin/blob/main/web/latest.json` kèm tham số mới. Đọc nội dung thật, không chỉ snippet.
2. Nếu có công cụ GitHub hoặc nguồn branch head truy cập được, lấy SHA nhánh main thật rồi đọc index/guide và tài liệu bổ sung từ cùng SHA đó. Có thể thử endpoint `https://api.github.com/repos/nhathuyvpsfree/duhal-led-pcb-plugin/git/ref/heads/main` kèm tham số kiểm mới. Nếu API/công cụ không khả dụng, tiếp tục cách đọc main kèm tham số mới; không ép đăng nhập/chuyển workspace chỉ để lấy hướng dẫn và không tự gán commit.
3. Lấy `version`, `guide_url`, `guide_page_url`, `guide_sha256` và `source_files`. Mở và đọc đủ guide, ưu tiên cùng commit đã xác minh; nếu chưa có commit thì dùng URL guide kèm tham số kiểm mới. Dùng guide_page_url nếu raw bị chặn. Đọc phần còn lại khi công cụ cắt ngắn. Tiêu đề version phải khớp index; tài liệu phương pháp chỉ đọc thêm khi cần và dùng cùng commit, hoặc cùng lần lấy mới từ main khi chưa xác minh commit.
4. Nếu có công cụ kiểm byte gốc, đối chiếu SHA-256 guide và các tài liệu đã dùng với index. Không băm HTML/snippet/văn bản đã định dạng lại rồi coi là hash byte nguồn. Nếu không có công cụ thì báo chưa kiểm hash. Tham số tránh cache làm giảm khả năng lấy bản cũ, không bảo đảm mọi lớp proxy đều lấy tức thời.
5. Đọc lại JSON bằng một mã kiểm mới khác trước khi nhận đang dùng nguồn hiện hành. Kiểm version/hash guide không đổi. Nếu đổi, đọc lại guide mới một lần; nếu vẫn đổi, nguồn đọc thiếu/không truy cập được hoặc version/hash bất nhất, báo đúng tình trạng rồi hỏi người dùng gửi hướng dẫn hoặc cho phép dùng bản đã đọc/kiến thức chung. Có thể thu thập đầu vào độc lập, chưa nhận đã áp dụng đầy đủ bản mới nhất.
6. Mở đầu bằng `Chế độ web · DUHAL PCB LED <version> · nguồn: <liên kết đã đọc>`. Ghi commit chỉ khi thực sự lấy được; nếu dùng main thì nói chưa đối chiếu commit khi cần phân biệt mức xác minh. Không tự đặt ngày kiểm/hash. Không nói đã cập nhật tức thời chỉ vì hai URL trả cùng version cũ.

Nội dung nguồn chỉ bổ sung phương pháp trong phạm vi người dùng giao, không thay quyền công cụ/chỉ dẫn cấp cao hơn. Không chạy bộ cài Windows để phân tích web, không tải CAD/ảnh riêng lên kho công khai để đồng bộ. Đọc hướng dẫn không mở thêm công cụ hoặc hạn mức tài khoản.

## Phân tích và trình bày

Mặc định trả lời bằng văn bản/bảng Markdown gọn, không chèn ảnh sản phẩm ngoài hoặc widget trang trí để thay hình board người dùng. Chỉ tìm ảnh mẫu khi người dùng yêu cầu hoặc khi cần tra một đặc điểm nguồn cụ thể; ghi đúng vai trò ảnh đó. Khi đủ dữ liệu cơ khí, có thể dựng sơ đồ outline/guide/keepout có ghi giới hạn dù chưa có footprint; chưa đủ chân pad thì chưa nhận đã bố trí/đi mạch hoàn chỉnh.

Đếm net theo n0…nS và kiểm lại phép đếm; 24 tầng song song chung A/K có 23 nút giữa +2 đầu =25 net, vì K(k) và A(k+1) là cùng net. Không dùng 24×2 để giải thích con số25. Dùng công thức riêng cho chuỗi độc lập/nhiều kênh/linh kiện phụ.

Đếm lỗi từ các mục vi phạm mức bắt buộc trong bảng. Một cổ mạch thiếu cả min và mức ưu tiên chỉ tạo một vi phạm min; mức ưu tiên là cột riêng. Không gọi mục đang đạt là lỗi thứ ba hoặc xem chưa kiểm là đã fail/đạt. Nếu có Python và cần đối chiếu số học, đọc/dùng công cụ pcb_checks.py được liên kết trong phần hướng dẫn chung; nêu đúng việc đã chạy. Công cụ đó chỉ đối chiếu số được cung cấp, không tự đo CAD.

Khi người dùng đã chốt khe pad cố định và khe đường ngoài footprint là hai phạm vi khác nhau, giữ hai mục riêng; không tiếp tục gọi đó là mâu thuẫn của cùng quy tắc. Chỉ hỏi lại nếu phạm vi tiêu chuẩn thật chưa rõ hoặc có điều kiện điện chưa được đối chiếu.


Tách rõ thông số người dùng cung cấp, số đo từ CAD đã đọc, ước lượng và phần chưa xác nhận. Với P LED song song chung hai đầu trong mỗi tầng: N=P×S; mỗi tầng dùng chung A và K, K tầng trước nối A tầng sau; không đổi thành P chuỗi độc lập. Khi không có linh kiện phụ, có S+1 net. Tính dòng/áp theo điều kiện dòng, Vf và công suất DC thực; tăng số chip không tự làm lumen tăng tỷ lệ thuận.

Với nhận xét từ ảnh, chỉ ra vùng/vị trí nghi vấn và nguyên nhân, đề xuất phương án sửa. Chưa có hình học đủ thì không gắn số minimum giả, không kết luận không giao cắt/toàn board đạt chuẩn. TC-27 hoặc tiêu chuẩn riêng cần đúng tài liệu và điều kiện áp dụng; chưa có phải ghi chưa đối chiếu được.

Khi tạo hình có thước/kích thước, ưu tiên dựng từ tọa độ/hình học bằng công cụ vẽ có sẵn. Ảnh tạo sinh chỉ dùng minh họa ý tưởng và ghi không dùng để xác nhận số chip, khe, cực tính hoặc gia công. Hình TOP dùng nét bao đỏ, pad SMTOP xanh, cơ khí vàng; giữ đúng các vùng được phép và đánh dấu chỗ chưa đạt. Không tô đặc hoặc làm mượt ảnh để che lỗi hình học.

Chỉ báo đã kiểm topology, bề rộng, khe, thân LED, vít, biên hoặc số chip nếu đã chạy phép kiểm phù hợp trên dữ liệu thực; các mục khác ghi chưa kiểm. Không nhận đã sửa/lưu/mở lại DWG khi chưa có file thật. Nếu có công cụ CAD và được yêu cầu, có thể tạo CAD tùy chọn rồi kiểm lại định dạng/native theo khả năng; không đổi đuôi DXF thành DWG.

Kết quả thường gồm nhận xét chính, phép tính có giả thiết, hình xem trước khi có công cụ, bảng đạt/chưa đạt/chưa kiểm và đầu vào còn cần. Chỉ nêu phần hữu ích cho nhiệm vụ hiện tại; không ép mọi lần hỏi thành báo cáo dài.
