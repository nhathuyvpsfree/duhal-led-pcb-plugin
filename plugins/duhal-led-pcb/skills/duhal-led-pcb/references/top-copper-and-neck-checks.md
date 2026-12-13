# TOP rộng, ôm pad và kiểm cổ mạch

Đọc khi đi/mở rộng mạch hoặc sửa hình xem trước theo cách DUHAL. Đây là phương pháp, không phải bộ kích thước mặc định. Lấy P/S, footprint, guide, khe, bề rộng và vít từ [đầu vào dự án](design-intake.md); dữ liệu các board mẫu chỉ là ví dụ.

## Cách đọc và thể hiện TOP

- Trong hai DXF mẫu DUHAL, TOP có các đường bao polyline rộng theo diện tích bao kín; `const_width=0` không có nghĩa mạch đồng rộng0 mm. Hai biên của một dải đồng không phải hai dây/net riêng. Xét contour, lỗ bên trong và kết nối với pad trước khi suy diện tích đồng.
- Mặc định hình xem trước theo lựa chọn người dùng: nét bao TOP đỏ, không tô mảng đỏ đặc. Giữ SMTOP xanh lá, cơ khí/outline vàng và chú giải keepout. Bề dày nét hiển thị không phải bề rộng vật lý của đường mạch.
- Hình nét bao và hình đồng đặc nếu cần kiểm nội bộ phải cùng một hình học. Không làm mượt riêng ảnh, tăng lineweight hoặc bỏ chi tiết hẹp để tạo cảm giác mạch đã rộng.

## Dải đồng và tiếp cận pad

Đi thành thanh/mảng rộng có ích theo từng net, liền với đúng pad. Rail A ôm/nối vào A; rail K ôm/nối vào K sau biến đổi xoay thật. Không để pad nối tới mảng rộng bằng một “cuống” rất mảnh. Giữ footprint LED và khe pad cố định; quyền đổi pad nguồn không cho phép đổi pad LED.

Mở rộng phần có ích quanh pad và thanh dẫn; bỏ nhánh đồng thừa/island không nối theo sơ đồ. Không lấy tổng diện tích đồng lớn làm bằng chứng tản nhiệt tốt. Với nhôm và driver không cách ly, đối chiếu yêu cầu giảm đồng thừa, điện dung/rò của đúng TC-27; phải có dữ liệu điện môi và thử nghiệm khi cần kết luận nhiệt/điện.

Nếu hai pad trong footprint cách0,8 mm còn đường mạch yêu cầu1,7 mm, báo hai phép đo riêng. Không dùng khe cố định làm lý do cho phép mọi đồng mới cạnh footprint xuống0,8 mm; cũng không âm thầm sửa footprint để làm đẹp báo cáo.

## Cung tròn và vùng vít

Với board/vòng thấu kính tròn, ưu tiên rail theo cung đồng tâm board. Ở vít tròn, dùng cung né đồng tâm vùng vít hoặc các cung chuyển tiếp tiếp tuyến phù hợp, giữ hai biên đồng mượt. Giữ dải rộng tại cửa vào/ra cung, không chỉ ở giữa cung.

Thiết kế lại đường đi tại chỗ chật thay vì chỉ buffer/dilate đường cũ: buffer có thể giữ cổ nhỏ cũ, tạo bướu, răng cưa, đầu nhọn hoặc mép lượn không đều. Nhiều rail song song quanh vít cần phân bổ lại hành lang cùng nhau; nới một rail có thể bóp rail bên cạnh.

Khi xuất CAD, ưu tiên ARC/bulge thật cho phần đã xác định là cung; kiểm lại hình học sau chuyển dạng. Tessellation dùng để đo/render phải có sai số đủ nhỏ so với dung sai đang xét. Không fit cung theo pixel rồi coi là kích thước CAD chính xác.

Keepout từ đầu vít: `R = Øđầu/2 + khoảng chừa mép đầu–đồng`. Kiểm tất cả vít/bao lắp ráp thực tế, không nhầm vòng SPTOP_DRL với lỗ vít. Ví dụ riêng đầuØ5:

| Vùng cấm tính từ tâm | Mép đầu vít đến đồng |
|---|---:|
|R7,5|5,0 mm|
|R7,0|4,5 mm|
|R6,5|4,0 mm|

Các con số này chỉ giải thích cách đo. Giảm keepout phải có phạm vi cho phép của dự án và vẫn đối chiếu tiêu chuẩn; ghi rõ vít nào dùng ngoại lệ, không tự đổi đồng loạt ngoài phạm vi đã duyệt hoặc tuyên bố đạt TC-27 chỉ vì người dùng cho phép giảm.

## Bề rộng nhỏ nhất khác khe cách điện

Kiểm từ mảng đồng thật gồm pad và đường. Tách bề rộng tối thiểu bắt buộc khỏi mục tiêu ưu tiên. “Chỗ chật≥1,0 mm, ưu tiên≥1,5 mm” là một lựa chọn dự án, không phải chuẩn cho mọi board.

Soát ít nhất các điểm dễ thắt: tiếp cận pad, đầu/cuối cung, vòng ngoài sát biên, cổ né vít, chuyển vòng và đường nguồn. Đường có hai đầu rất rộng vẫn có thể thắt còn0,4–0,8 mm. Liên thông điện đúng không chứng minh bề rộng đủ; khe≥1,7 mm cũng không chứng minh đường rộng≥1,0 mm.

Có thể dùng erosion/opening với bán kính `w/2`, rồi xét kết nối các pad bắt buộc theo net, để phát hiện cổ nhỏ hơn bề rộngw. Giữ footprint cố định được phân biệt trong phép thử; đừng đếm mọi mẩu nhỏ không mang pad là một lỗi liên thông. Phép này là sàng lọc, không thay đo/DRC bề rộng hoặc kiểm tải dòng. Lát cắt hướng tâm quanh vít chỉ là số đo trên vùng/lát đã kiểm, không phải minimum toàn board.

Đối chiếu bề rộng theo từng đoạn và nguyên nhân: bị biên, vít, pad cố định, thân LED hay đồng lân cận giới hạn. Nếu cần, trình bày các lựa chọn còn khả thi: tái phân bổ đồng/cung, xoay trong phạm vi cho phép, dịch vòng/nguồn hoặc đổi P/S. Những thay đổi vượt phạm vi đã duyệt phải hỏi người dùng trước khi áp dụng.

## Độ chính xác và kiểm sau sửa

- Không dùng bề rộng seed/centerline trong JSON router làm bề rộng của copper polygon cuối. Ghi rõ dữ liệu legacy, thiết kế danh định, minimum đo được và số đo lấy mẫu.
- Mọi lần rộng/thu/bo/dời/xoay phải kiểm lại net/pad, cổ mạch và khe với đồng lân cận, thân LED, biên/vít/lỗ. Một cải thiện ở chỗ A có thể làm chỗ B lỗi.
- Giữ nguyên hình footprint sau biến đổi cứng. Warp cả copper polygon có thể bóp méo pad; nếu dùng làm seed thì dựng lại pad đúng nguồn và tái kiểm toàn bộ phần liên quan trước xuất.
- Tách nhiễu tọa độ đã chứng minh khỏi vi phạm thật. Chỉ dùng tolerance số học được ghi rõ, rất nhỏ so với quy tắc chế tạo và không bỏ qua lỗi có kích thước thật. Ví dụ1,696 mm vẫn chưa đạt1,700 mm; không làm tròn thành đạt. Không tăng vùng loại trừ quanh pad để che đường đi sát pad.

## Bàn giao trung thực

Xuất tổng thể, nguồn và các vùng hẹp phóng to, TOP dạng nét theo lựa chọn người dùng. Gắn dấu A/B hoặc tọa độ/LED ID vào phần chưa đạt; ghi yêu cầu, số đo và đề xuất còn chờ chọn.

Tách trạng thái của từng kiểm tra. Nếu topology/khe đạt nhưng hai cổ mạch chưa đạt, bản vẫn chưa đạt toàn bộ yêu cầu. “Tạm ổn” về hình không thay đổi kết quả đó. Bảng thông số phải lấy cùng revision với ảnh; chưa đo Cu, điện môi, nhiệt, điện/rò hay quang thì ghi chưa xác nhận. Không phát hành CAD gia công hoặc ghi đạt chuẩn chỉ từ hình đẹp/AutoCAD AUDIT.
