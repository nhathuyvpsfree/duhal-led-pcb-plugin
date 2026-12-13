# Bố trí, đi mạch và kiểm tra PCB LED

Áp dụng đầu vào của dự án hiện tại theo [design-intake.md](design-intake.md) và cách mắc theo [led-connections.md](led-connections.md). Các board mẫu là ví dụ phương pháp; không kế thừa số vòng, lỗ, pitch, khe, độ rộng hoặc điện áp của chúng sang board khác.

## Đọc hình học và lập vùng làm việc

Trên bản sao nguồn, xác định outline thực, lỗ vít/lỗ dây/rãnh, block LED và pad nguồn, phần thân/vùng bố trí, đường guide/thấu kính và các vùng cấm. Đọc sau phép dịch/xoay/tỉ lệ INSERT. Xác nhận đơn vị: kho DUHAL đã khảo sát dùng mm, dự án hoặc file ngoài kho vẫn cần kiểm đơn vị/tỉ lệ.

DWG cần được đọc bằng công cụ native hoặc xuất snapshot DXF qua công cụ sẵn có; khi người dùng yêu cầu computer use thì dùng công cụ/skill tương ứng. Core Console là phương án đã dùng được, nhưng kiểm khả năng thực thi và đường dẫn hiện tại. Không đo số liệu gia công từ pixel ảnh.

File có nhiều hình thì chọn đúng board trước khi sửa. Không xóa hình mơ hồ hoặc thay nguồn. Outline còn đầu hở/đoạn dựng thì ghi rõ chưa chốt biên gia công. Source thay đổi so với snapshot thì kiểm lại; không gắn audit cũ vào bản mới.

## Bố trí theo hình dạng và quang học

- Board thanh/hình chữ nhật: phân bố theo hàng/lưới và chiều dài khả dụng, chừa đầu nối, vít và chuyển nhóm. Giữ footprint, không kéo giãn chip theo chiều dài board.
- Board tròn: theo vòng/dải thấu kính nếu dự án có; cũng có thể theo hàng/cột hoặc vùng khác nếu yêu cầu cho phép. Không tự tạo vòng thấu kính cho mọi board tròn.
- Với các cung, tính chiều dài khả dụng sau trừ vùng cấm; chia mật độ theo chu vi khả dụng thay vì ép số chip bằng nhau trên mọi vòng. Nếu cần pitch chord d trên R, bước góc là2 asin(d/(2R)).
- Giữ tâm/hướng theo phạm vi được giao. Quyền dịch một vòng hoặc xoay nửa vòng của một dự án không áp cho dự án khác. Kiểm cả cặp chip khác vòng và vùng đầu/cuối cung.
- Chừa cửa chuyển tầng/chuỗi. Có thể trải nhóm qua nhiều hàng/vòng nếu đúng sơ đồ và được bố trí như vậy. Khoảng chuyển nhóm có thể rộng hơn pitch thường; mô tả đúng sự đều của bố trí.
- Không đủ chỗ thì chỉ ra xung đột số chip/pitch/guide/keepout và đề xuất thay; không bỏ chip, giảm khe hoặc đổi P/S âm thầm.

## Dựng đường đồng theo netlist

Phân biệt hai kiểu tầng song song và chuỗi song song. Đi thanh chung/nhánh ngắn/đường chuyển nhóm đúng topology, không áp hai thanh A/K theo cung cho mọi dạng board. Dùng mảng đồng rộng trong phần trống có ích, bo/uốn chuyển hướng và né cơ khí theo yêu cầu.

Với yêu cầu TOP rộng, ôm pad, bo cung né vít hoặc hình nét giống DXF mẫu, đọc [đồng TOP và cổ mạch](top-copper-and-neck-checks.md). Đừng chỉ tăng bề dày nét vẽ hoặc buffer toàn bộ seed path rồi xem đó là định tuyến đã tối ưu.

Xoay chip phải giữ cực tính. Không suy A/K bằng vị trí trái/phải trên màn hình; đọc block và biến đổi cùng ký hiệu. Tiếp cận đúng cạnh pad, không luồn đường giữa hai pad hoặc xuyên thân chip. Cửa tiếp cận dùng cho đúng net/pad, không mở cửa quá rộng để hợp thức hóa đường xuyên thân.

Tách vùng driver/DOB/linh kiện khác nếu thuộc sơ đồ. Tách mỗi kênh màu và các ngõ nguồn theo yêu cầu, kiểm trạng thái điều khiển. Không tự dùng via/cầu nối/lớp khác ngoài phạm vi đã xác định.

## Đo khe và bề rộng

- Dựng đồng thực gồm pad và đường có bề rộng; đường biến đổi bề rộng phải xét từng đoạn. Đo mép–mép khác net, không đo khoảng cách đường tâm rồi coi là khe đồng.
- Kiểm cả đường mới với đồng cũ và pad của chip khác. Giao cùng net có thể là nối chủ ý; giao/chạm khác net là lỗi.
- Giữ hình học footprint đã chọn; báo khe pad cố định riêng với khe đường mạch. Ví dụ2835_V4 có khe pad0,8 mm, không đồng nghĩa mọi đường mạch được dùng khe0,8 mm.
- Mức khe/creepage/clearance lấy từ tiêu chuẩn và điện áp/driver/vật liệu của dự án; cặp chênh điện áp lớn có thể cần mức khác. Với driver không cách ly còn xét common-mode, vỏ/PE và trạng thái lỗi theo yêu cầu áp dụng.
- Với đầu vít tròn ØH và khoảng chừa từ đầu vít g, keepout tròn tối thiểu R=H/2+g, đo từ tâm cơ khí thật. Xét đầu/long đen/bao lắp ráp lớn nhất; không thay ØH bằng Ølỗ khoan. Dùng số/vị trí vít hiện tại, kể cả trường hợp không có vít.
- Đồng–outline, đồng–lỗ dây và khoảng chip phải theo cách đo đã chọn: mép/tâm/bao cơ khí. Lỗ kem SPTOP_DRL không tính là lỗ khoan.
- Bề dày nền nhôm/FR4 khác bề dày đồng và điện môi. Chưa biết Cu/stack-up thì ghi chưa xác nhận; không tự nhận1oz hoặc35µm. Bề rộng xét dòng từng đoạn, nhiệt và sụt áp; thanh nguồn mang dòng tổng khác nhánh chip.
- Kiểm bề rộng nhỏ nhất độc lập với khe cách điện, đặc biệt cổ né vít, nối hai mảng và cửa vào pad. Đếm net/liên thông không phát hiện hết cổ mạch quá hẹp. Minimum hình học đã đo, bề rộng seed và lát cắt lấy mẫu là ba loại số liệu khác nhau.

## Kiểm tra và xuất

1. Đủ LED từng board/cụm/kênh và theo topology, đúng footprint/polarity/hướng/vùng quang học.
2. Hợp đồng theo net, kiểm liên thông và ánh xạ pad, không hở/chập; đối chiếu sơ đồ chứ không chỉ đếm polygon.
3. Kiểm xâm lấn thân, khe khác net, pad khác chip, biên và toàn bộ lỗ/bao vít hiện tại. Nêu minimum, vị trí/cặp net và số đo của bản vừa làm.
4. Hình thể hiện đường bao TOP đỏ không tô đặc theo cách DUHAL đã chốt, chip, nguồn, cơ khí/keepout và nhóm điện; xem tổng thể, vùng nguồn và vùng hẹp phóng to. Dùng cùng hình học với bản được đo, không làm mượt ảnh để che cổ mạch/khe lỗi. Đánh dấu chỗ chưa đạt và ghi số đo/mức yêu cầu.
5. Xuất đúng loại yêu cầu. DWG cần lưu thật, mở lại native/round-trip và đối chiếu chip, vị trí/xoay, pad, đồng, bề rộng và sơ đồ. AutoCAD AUDIT không thay kiểm net và khe.

Kiểm hình học không tự chứng minh đạt nhiệt, quang, điện môi, rò/surge hay sản xuất. Báo phần đã kiểm và phần cần thử/xác nhận. Không làm thêm một bộ kiểm chuẩn đầy đủ ngoài nhiệm vụ chỉ dựng cơ khí hoặc xem mẫu.

Trước khi tổng hợp, phân biệt một lỗi bắt buộc với một mục tiêu ưu tiên chưa đạt tại cùng vị trí. Bảng có khe1,74 đạt min1,70, cổ0,92 thiếu min1,00 và cách đầu vít4,60 thiếu min5,00 thì có hai vi phạm bắt buộc, không phải ba; ưu tiên cổ1,50 là thông tin bổ sung. Mục thiếu số đo ghi chưa kiểm, không gán đạt/fail từ hình đẹp.

Kết quả phải tách riêng: số LED/cách mắc, liên thông, chập, thân LED, khe khác net, bề rộng/cổ mạch, đầu vít, biên và vùng quang học. Một script in “PASS” cho khe/liên thông không cho phép bỏ qua mục bề rộng đang fail. Mọi thay đổi đồng/pad/vòng sau lần đo làm hết hiệu lực số đo liên quan; cập nhật hình và phiếu từ chính revision cuối.
