# Đầu vào cho thiết kế mới và sửa CAD có sẵn

Mục tiêu là đủ dữ liệu để vẽ đúng board hiện tại. Không đưa toàn bộ danh sách dưới đây thành một bảng hỏi dài ngay lập tức. Đọc yêu cầu, bản vẽ và thông tin đã có, sau đó hỏi nhóm còn thiếu liên quan bước sắp làm. Cả vẽ mới và đổi số chip/đi lại mạch trên DXF/DWG đều dùng bộ đầu vào này.

## Hai luồng bắt đầu

### Chưa có CAD

Hỏi người dùng có bản cơ khí, hình thấu kính hoặc mẫu đã đo không. Nếu chưa có, cần kích thước đủ để dựng outline và lỗ đúng vị trí. Chưa biết P/S thì có thể nhận chip/driver/mục tiêu để đề xuất theo tài liệu cách mắc LED; không ép người dùng tự chọn một cấu hình khi họ muốn được tính giúp.

### Đã có DXF/DWG

1. Xác định file/revision và board cần sửa. Nếu file có nhiều board, hai nửa A/B, hình trái/phải hoặc panel, xác định đối tượng và số chip tính cho một board hay cả panel.
2. Đọc đơn vị, outline/đường kín thực tế, số/vị trí/đường kính lỗ, block LED/nguồn, biến đổi INSERT, lớp đồng và nhãn cực. Nếu chỉ có ảnh thì không xem kích thước pixel là số đo gia công.
3. Tóm tắt dữ liệu đã đọc với nguồn: ví dụ “board…, lỗ…, footprint…, nhãn cấu hình…”. Nhãn P/S hoặc số chip trên chữ chưa thay thế kiểm tra cấu trúc thật.
4. Lấy yêu cầu đích: số LED, cách mắc, chip, driver, thông số khe/vít và phạm vi được thay. Nếu người dùng đã nói chỉ thay chip/đường đi thì giữ cơ khí; không hỏi lại điều đó trừ khi hình học gây xung đột hoặc có nhiều outline để chọn.
5. Dữ liệu nào đọc được rõ thì dùng, dữ liệu nào còn thiếu thì hỏi. Đặc biệt đường kính lỗ không cho biết đường kính đầu vít/long đen; lỗ ra dây không tự cho biết số/cực/kích thước pad nguồn; file cũ không tự cho biết driver và tiêu chuẩn mới.

## Nhận dạng biến thể trước khi hỏi

Nếu file có x2/nhiều cụm, kênh màu, mạch DOB, ký hiệu L/N, footprint bị phá block hoặc tên/thư mục/nhãn không khớp, đọc [câu hỏi theo cấu trúc board](board-variants.md). Xác định một board hay cả bộ sản phẩm, cách nối giữa các module, mạng LED riêng hay cả mạch nguồn, và nguồn dữ liệu được duyệt. Không tự nhân số chip, đổi điện áp hoặc kế thừa một mẫu cũ.

## Các trường cần làm rõ

| Nhóm | Thông tin cần có | Cách hỏi khi còn thiếu |
|---|---|---|
| Công việc | Tên/model, mục đích, công suất/mục tiêu, vẽ mới hay sửa phần nào | “Bạn muốn giữ những phần nào và thay phần nào trên board này?” |
| Đơn vị và outline | mm/mil/inch; tròn: đường kính; chữ nhật: dài×rộng; hình đặc biệt: cung, góc bo, tai, khuyết, rãnh và tọa độ mốc | “Board hình gì, kích thước phủ bì bao nhiêu? Có biên cơ khí/DXF để lấy đúng hình không?” |
| Lỗ vít | Có/không, số lượng, Ølỗ, tâm theo tọa độ/PCD hoặc bản cơ khí, Øđầu vít, long đen, khoảng đồng đo từ mép nào | “Có bao nhiêu lỗ vít, Øbao nhiêu, tâm ở đâu? Đầu vít/long đen lớn bao nhiêu và phải chừa đồng từ mép nào?” |
| Lỗ/rãnh dây | Có/không, số lượng, Ø/kích thước rãnh, vị trí; yêu cầu cách đồng/biên và cách đưa dây vào | “Lỗ ra dây nằm ở đâu, Øbao nhiêu, hay dây hàn ở cạnh board?” |
| Pad/đầu nối nguồn | Số pad/cực, kích thước bao toàn footprint hay từng ô hàn, hình dạng, số ô hàn, vị trí/hướng, mã connector hoặc dây hàn trực tiếp | “Kích thước này là bao toàn footprint hay mỗi ô hàn? Giữ hai ô trên–dưới hay dùng một ô liền? Các ngõ nguồn đặt ở đâu?” |
| LED/footprint | Mã chip đầy đủ, package, phiên bản block, Vf/dòng làm việc/giới hạn; CCT/màu; dữ liệu lumen nếu cần tính quang | “Dùng chip mã nào và footprint nào? Có datasheet/tem cuộn hoặc block để lấy đúng chân không?” |
| Số chip/cách mắc | Số chip mỗi board/mỗi màu; P/S hoặc yêu cầu đề xuất; tầng song song hay chuỗi song song; phần được phép thay | “Bạn muốn bao nhiêu LED và mắc kiểu nào, hay cần tôi chọn P/S theo driver?” |
| Nhiều màu/kênh | Kênh độc lập, chung +/chung − hay nguồn riêng; bật riêng/cùng; cách xen kẽ; pad nào điều khiển màu nào | “Các màu có chung cực không, và bật từng pad thì màu nào phải sáng?” |
| Driver | Model, CC/CV, điện áp ra min/max, dòng cài thực, công suất giới hạn, điện áp hở tải/OVP nếu có, cách ly/không cách ly, dimming | “Bạn gửi nhãn hoặc dòng OUTPUT của driver; dòng đang cài bao nhiêu và đầu ra có cách ly không?” |
| Vật liệu | Nhôm/FR4/khác, nền dày bao nhiêu, số lớp đồng, Cu µm/oz, điện môi/PTI nếu tiêu chuẩn cần, điều kiện tản nhiệt | “Board vật liệu gì, dày bao nhiêu, đồng bao nhiêu? Phần nào chưa rõ tôi sẽ ghi chờ xác nhận.” |
| Quang học/bố trí | Thấu kính/diffuser, các dải/vòng được đặt chip, tâm bắt buộc hay cho lệch, mật độ, pitch, vùng không đặt linh kiện | “LED cần theo vòng/hàng/dải nào? Có phải giữ tâm giữa dải và có vùng cấm không?” |
| Quyền sửa/xoay | Giữ tâm chip hay được bố trí lại, cho xoay từng chip/nửa vòng/cả vòng, giữ pad/biên/lỗ hoặc được chuyển | “Có được dịch và xoay chip để mở đường đi, hay giữ nguyên vị trí/hướng?” |
| Khoảng cách/độ rộng | Tiêu chuẩn/phiên bản; khe đồng theo điện áp; đồng–biên/lỗ/đầu vít; tâm–tâm/mép–mép chip; bề rộng tối thiểu bắt buộc khác mức ưu tiên; tải dòng | “Khoảng chừa vít đo từ tâm, mép lỗ hay mép đầu vít? Bề rộng chỗ chật tối thiểu bao nhiêu, mức ưu tiên ở chỗ thoáng là bao nhiêu?” |
| Phạm vi mạch | Board LED thuần hay có driver/DOB/linh kiện phụ; 1/2 lớp; có được dùng via/cầu nối không | “Chỉ bố trí LED hay cả mạch nguồn/DOB? Đi một lớp hay nhiều lớp?” |
| Điều kiện đèn | Trong nhà/ngoài trời, nhiệt/ẩm, PE vào vỏ hay loại cách điện khác; yêu cầu nhiệt/quang/IP khi thuộc nhiệm vụ | “Đèn dùng ở môi trường nào và vỏ/tản nhiệt có PE không?” |
| Công suất/quang | Công suất AC bộ đèn hay DC board, lumen trước/sau thấu kính, giá trị đo hay mục tiêu | “Công suất và lm/W bạn yêu cầu tính trên board hay đèn hoàn chỉnh?” |
| Bàn giao | Chỉ hình, DXF/DWG, bản AutoCAD mong muốn, số phương án, bảng thông số, có bước xem trước theo yêu cầu không | “Bạn cần hình xem trước hay xuất CAD luôn; cần kèm bảng thông số không?” |

“Không có lỗ”, “không dùng thấu kính” hoặc “chỉ hàn ở cạnh” là đầu vào hợp lệ. Không tự tạo lỗ trung tâm hoặc các vòng thấu kính như board mẫu. Không yêu cầu datasheet/quang thông/IP để bắt đầu một việc chỉ dựng cơ khí nếu các thông số đó chưa ảnh hưởng phần đang làm.

## Mẫu câu hỏi khởi đầu ngắn

### Thiết kế mới, gần như chưa có thông tin

“Để bắt đầu, bạn cho tôi ba nhóm thông tin:

1. Outline: hình dạng/kích thước, lỗ vít và lỗ dây (Ø, số lượng, vị trí; có bản cơ khí thì gửi đường dẫn).
2. LED và điện: mã chip, số chip/cách mắc mong muốn hoặc nhãn driver để tôi đề xuất P/S; một màu hay nhiều kênh.
3. Ràng buộc: vật liệu, vùng/thấu kính cần đặt LED, tiêu chuẩn khoảng cách và đầu ra bạn cần.

Tôi sẽ hỏi tiếp phần còn thiếu sau khi đọc dữ liệu này.”

### Có CAD và chỉ đổi số LED/đi mạch

“Tôi sẽ đọc outline, lỗ, pad và footprint trong file trước. Bạn cho tôi số LED/cấu hình đích, giữ hay đổi cách mắc, mã chip/driver dùng sau sửa và yêu cầu khe điện/vùng vít. Những kích thước đã rõ trong CAD tôi sẽ đưa vào bảng tóm tắt, chỉ hỏi lại khi có mâu thuẫn hoặc phần cần chọn.”

Đây là mẫu để điều chỉnh, không đọc nguyên văn khi người dùng đã cung cấp một phần. Không lặp câu hỏi “giữ hay đổi cách mắc” nếu họ đã mô tả rõ topology đích.

## Tóm tắt làm việc trước khi vẽ

Giữ một bảng/ngắn gọn trong hội thoại hoặc hồ sơ tác vụ:

- Đã biết: giá trị, đơn vị, từ lời người dùng hay từ CAD nào.
- Đích: số chip/kênh, sơ đồ mắc và phần cần sửa.
- Cố định/được đổi: cơ khí, footprint, vị trí/hướng, P/S.
- Các mức thiết kế: khoảng đồng, cách đo vít, biên, pitch, vật liệu.
- Còn thiếu/giả thiết: nêu rõ phần công việc phụ thuộc và phần có thể tiếp tục.

Không biến tóm tắt này thành bước xin duyệt bắt buộc mới. Nếu dữ liệu đủ và người dùng đã giao thực hiện, tiến hành. Nếu N không khớp P×S, driver ngoài dải hoặc cách đo khe mâu thuẫn thì hỏi để giải quyết, không tự đổi số liệu.

## Làm rõ những cách nói dễ gây nhầm

- “Thu vùng vít xuống6,5 mm”: xác nhận R/Ø hay khoảng mép–mép trước khi sửa. ĐầuØ5, vùng cấmR6,5 từ tâm thì khoảng mép đầu tới đồng là4 mm; không phải6,5 mm.
- “Pad4×6”: xác nhận bao toàn footprint, vùng đồng hay cửa hàn/từng ô. Hai ô hàn trên–dưới trong một footprint4×6 không phải mỗi ô4×6. Giữ hình dạng đã chọn; không tự chuyển hai ô thành một ô liền.
- “Đường to tối thiểu1–1,5”: khi ảnh hưởng kết luận đạt/chưa đạt, chốt mức thấp nhất bắt buộc và mức ưu tiên. Không tự dùng mức thấp hơn để hợp thức hóa chỗ chật.
- “Được dịch chip”: ghi được dịch vào/ra/theo cung, giới hạn dải thấu kính, áp dụng từng chip/nửa vòng/cả vòng và quy tắc xoay; quyền của một lần sửa không áp cho vòng khác chưa được duyệt.

Khi cần lựa chọn mới, nêu thay đổi có thể xét được: vòng nào, bao nhiêu chip, R hiện tại → R đề xuất, tác động tới khe/cổ mạch/vít và phần vẫn giữ. Đừng hỏi lại thông tin đã có trong CAD/hội thoại hoặc chỉ hỏi chung chung “có cho tối ưu không?”.
