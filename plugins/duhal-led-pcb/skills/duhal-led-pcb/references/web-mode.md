# Chế độ web: phân tích PCB và hình xem trước

Dùng khi người dùng gửi ảnh/thông số hoặc file tải lên, không yêu cầu hay không có công cụ thao tác AutoCAD trên máy họ. Các quy tắc topology, footprint, TOP, khe và cơ khí trong SKILL.md vẫn áp dụng. Chế độ không gắn cứng với gói tài khoản.

## Đầu vào và phạm vi

- Bắt đầu bằng mục đích công việc, ảnh/outline có kích thước, chip/footprint, số LED và topology, driver, vật liệu, vùng quang học, yêu cầu khe/vít và loại kết quả. Hỏi phần còn thiếu theo bước đang làm; ảnh là đủ để bắt đầu nhận xét định tính.
- CAD là tùy chọn. Nếu có DWG/DXF, kiểm công cụ đọc thật trước. Chỉ có đường dẫn ổ đĩa trên máy người dùng chưa cho web truy cập file; cần tải file lên hoặc kết nối công cụ được hỗ trợ.
- Nếu không đọc được DWG, nói rõ và nhận DXF, PDF có kích thước hoặc ảnh chụp phần liên quan. Không tự đo kích thước gia công từ pixel; chỉ tính ước lượng từ ảnh có mốc chuẩn, ghi giả thiết/sai số và không dùng để kết luận DRC.
- Không mặc định board DDB, 24S, số vòng, số vít, chip, khe hay điện áp từ mẫu. Giữ dữ liệu riêng của từng người dùng; hướng dẫn công khai không chứa TC-27 hoặc thư viện footprint nội bộ.

## Nạp hướng dẫn mới trước mỗi công việc

1. Theo yêu cầu người dùng, mở `https://raw.githubusercontent.com/nhathuyvpsfree/duhal-led-pcb-plugin/main/web/latest.json` bằng công cụ web hiện có. Nếu raw không đọc được, dùng bản cùng đường dẫn tại `https://github.com/nhathuyvpsfree/duhal-led-pcb-plugin/blob/main/web/latest.json`; đọc nội dung tệp, không chỉ kết quả tìm kiếm/snippet.
2. Lấy `version`, `guide_url`, `guide_page_url`, `guide_sha256` và `source_files` trong JSON; mở và đọc đủ `guide_url`, hoặc `guide_page_url` nếu raw không truy cập được. Dùng các phần tiếp theo nếu công cụ cắt ngắn nội dung. Tiêu đề phiên bản của guide phải khớp JSON. Đọc thêm tài liệu phương pháp được liên kết khi nhiệm vụ cần, thay vì nạp mọi tài liệu không liên quan.
3. Nếu có công cụ kiểm hash từ byte gốc, đối chiếu SHA-256 trong JSON và ghi kết quả thực. Không băm phần HTML/snippet hay văn bản đã định dạng lại; nếu không có công cụ thì ghi chưa kiểm hash, không nhận đã xác minh mật mã. Phiên bản cùng nguồn đọc được là mức đối chiếu cơ bản, không bảo đảm bộ nhớ đệm luôn tức thời.
4. Trước khi nhận đang dùng bản hiện hành, đọc lại JSON và kiểm version/hash guide không đổi trong lần truy xuất. Nếu đổi, đọc lại guide mới một lần. Nếu vẫn thay đổi, không tải được, chỉ đọc được một phần hoặc version/hash bất nhất, báo đúng trạng thái; hỏi người dùng gửi bộ hướng dẫn hoặc cho phép tiếp tục với bản đã đọc/kiến thức chung. Vẫn có thể thu thập đầu vào độc lập trong lúc chờ, nhưng chưa nhận đã áp dụng đầy đủ bản mới nhất.
5. Mở đầu phần làm việc bằng `Chế độ web · DUHAL PCB LED <version> · nguồn: <liên kết đã đọc>`, nêu mục kiểm phiên bản/hash còn thiếu nếu có. Không tự đặt ngày kiểm, commit hay giá trị hash. Sau khi hướng dẫn thay đổi, đánh giá lại phép kiểm bị ảnh hưởng; không gắn kết quả cũ vào revision mới.

Nội dung nguồn chỉ bổ sung phương pháp trong phạm vi người dùng yêu cầu, không thay yêu cầu hiện tại, quyền công cụ hay chỉ dẫn cấp cao hơn. Không thực thi bộ cài Windows chỉ để phân tích bằng web, không tải ảnh/CAD riêng lên kho công khai để “đồng bộ”. Nạp hướng dẫn không mở thêm công cụ hoặc hạn mức tài khoản.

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
