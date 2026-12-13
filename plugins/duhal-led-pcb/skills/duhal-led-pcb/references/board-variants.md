# Câu hỏi theo cấu trúc board

Đọc khi nguồn có nhiều cụm, nhiều kênh, driver tích hợp, footprint đã phá block hoặc thông tin không khớp. Đây là kiến thức phương pháp; không coi một mẫu cũ là cấu hình mặc định hay bản được duyệt sản xuất. Kết hợp [đầu vào chung](design-intake.md) và [cách mắc](led-connections.md), chỉ hỏi mục còn thiếu liên quan bước kế tiếp.

## Xác định đối tượng và đơn vị đếm

- Một hình CAD là một PCB, một phần PCB, panel nhiều PCB hay cả bộ đèn? Có bao nhiêu PCB/module/cụm quang trong một sản phẩm? Số LED/công suất/P/S đang ghi cho mỗi board, mỗi kênh, mỗi driver hay toàn bộ sản phẩm?
- Với ký hiệu `x2`, `2x`, `DM`, hai màu hoặc nhiều ngõ nguồn: hỏi ý nghĩa của số nhân. Các module nối tiếp, song song ở đầu/cuối, dùng hai driver độc lập hay chung một nguồn? Điện áp/dòng trên nhãn thuộc một module hay cả bộ? Không nhân đôi hoặc gộp topology chỉ từ chữ x2.
- Có nhiều phiên bản/hình trong một file: xác định đúng phần cần làm, phần chỉ để tham khảo và revision hiệu lực. Hỏi số lượng mỗi loại/khả năng dùng chung cơ khí khi nhiệm vụ cần.

## Tên file, nhãn và CAD không khớp

Lập ba cột: thông tin tên/thư mục, chữ trong bản vẽ, hình học/liên thông thực đọc được. Ví dụ tổng chip trong tên không khớp P×S hoặc điện áp tên file khác điện áp nhãn. Trình bày mâu thuẫn cụ thể và hỏi nguồn có thẩm quyền trước khi dùng giá trị đó để thiết kế. Chỉ có nhãn không đủ xác nhận topology; cũng không lấy số contour TOP làm số net điện.

Trong kho có quy ước lấy tên thư mục làm chuẩn vật liệu nếu chủ kho đã xác nhận thì áp dụng đúng phạm vi đó; không áp thành quy tắc cho kho của người khác. Mâu thuẫn điện, số chip hoặc revision vẫn phải được giải quyết theo dữ liệu thật, không âm thầm sửa nhãn.

`$INSUNITS=0` là metadata chưa khai đơn vị, không tự chứng minh bản vẽ dùng inch. Nếu người dùng đã xác nhận mm cho bộ file thì ghi nguồn xác nhận và kiểm kích thước tham chiếu; không hỏi lại đơn vị chỉ vì metadata bằng 0. Nếu chưa được xác nhận, hỏi trước khi scale hoặc đo gia công.

## Chọn nhóm câu hỏi phù hợp

| Kiểu board | Cần làm rõ thêm trước khi thiết kế |
|---|---|
| LED thuần, driver rời, một chuỗi | Nguồn CC/CV và giá trị cài thực, Vf chip tại dòng/nhiệt xét, số LED, topology, cực nguồn và vùng quang học; giữ hay đổi cơ khí/footprint |
| Nhiều LED song song trong từng tầng | Các nút giữa có chung A/K hay các chuỗi độc lập, số chip mỗi tầng, chia dòng, khả năng đổi P/S; thanh mang dòng tổng khác nhánh chip |
| Hai màu hoặc nhiều cụm/kênh | Số chip/P/S từng kênh, chung +/− hay hai đầu riêng, bật riêng/cùng, ánh xạ pad, số driver; không nối output độc lập khi chưa thuộc sơ đồ |
| Nhiều PCB/module trong một đèn | Số board/module, cách nối giữa chúng, công suất/điện áp/dòng của từng phần và toàn bộ, thứ tự dây/đầu nối và yêu cầu thay từng board hay cả bộ |
| Board chữ nhật hoặc đèn rọi | Thấu kính phản xạ từng chip hay quang học chung, tọa độ tâm LED/hàng/lưới, vùng vít/gá ở góc, chuẩn kích thước biên, đầu nối, giữ vùng đồng để tản nhiệt |
| Board tròn có tai/khuyết/rãnh | Mốc góc/chiều lắp, vị trí khuyết và rãnh mở dùng gá/vít hay thoát dây, biên gia công thật, tâm vít/bao đầu, vùng đặt LED được phép; không tự đặt LED theo vòng nếu không có yêu cầu quang học |
| DOB hoặc có nguồn trên cùng PCB | Yêu cầu chỉ đổi vùng LED hay cả mạch nguồn? Cần sơ đồ/BOM, mã và footprint linh kiện, vùng giữ nguyên, input AC/DC và L/N/PE, sơ đồ chỉnh lưu/IC/linh kiện bảo vệ nếu có, vật liệu/điện môi và tiêu chuẩn áp dụng. Không chỉ dùng nhãn P/S để vẽ lại toàn bộ mạch |

Với DOB, nhãn F/MOV/DB/U/RS/L/C/R chỉ giúp nhận dạng vùng có linh kiện phụ; chưa đủ khẳng định mã, giá trị hoặc chức năng chính xác. Không suy đầu vào cách ly từ công suất hoặc tên file. Không áp S+1 cho toàn bộ net của mạch có chỉnh lưu, driver hay linh kiện phụ; chỉ tính riêng mạng LED khi sơ đồ cho phép.

## Footprint, phép biến đổi và dữ liệu chế tạo

- File còn INSERT thì đọc cả lồng block, scale và góc xoay; scale âm có thể là phép lật. Hỏi mặt nhìn/mặt lắp và quyền lật/xoay khi ảnh hưởng cực tính hoặc cơ khí. Không đọc A/K theo trái/phải trên ảnh.
- File đã phá block thì nhận dạng bằng cặp pad, hình thân, dấu cực, vị trí lặp và liên thông. Không đếm INSERT=0 thành không có LED; không đếm mọi hình SMTOP, SOLID chữ/logo hoặc lỗ kem thành chip.
- Có footprint đời cũ thì hỏi giữ đúng hình đang sản xuất hay chuyển sang footprint đích. Không tự thay bản cũ thành V4/V3 chỉ vì thư viện mới có tên tương tự. Với 5050, xác nhận mã chip, số pad/die, cực tính, điện áp và cửa stencil; không dùng quy tắc pad nhỏ/lớn của LED khác.
- GLOBAL_LAYER hoặc lớp 0 có thể chứa biên/lỗ/rãnh, không chỉ OUTLINE. TOP có thể có ARC, SPLINE, LINE, polyline hở, chữ hoặc mảng kín; đánh giá chuỗi biên, khe nhỏ và các đường phụ trước khi dựng đồng. Không tự đóng/chữa hình học mơ hồ rồi coi đã giữ đúng thiết kế.
- Chữ nằm trên TOP là đối tượng cần xác định có phải đồng thật hay lớp bị dùng nhầm; hỏi nếu liên quan CAM/khe/copper island. Không tự chuyển lớp hoặc xóa logo/chữ để làm đẹp.
- SPTOP_DRL là cửa kem trong kho đã xác nhận, có thể nhiều cửa trên một pad; không phải lỗ vít và không phải mỗi vòng tròn tương ứng một chip. Hỏi stencil nếu nhiệm vụ thay pad/cửa hàn ảnh hưởng sản xuất.
- Kích thước ghi trên bản vẽ, đường tâm outline và bbox có tính bề dày nét có thể khác nhau. Xác định kích thước thành phẩm, đường biên gia công, cách đo lỗ/rãnh và yêu cầu panel/V-cut/router khi phạm vi bàn giao cần. Không suy kích thước PCB chỉ từ bbox của chữ hoặc nét có bề rộng.

## Cách hỏi gọn

Sau khi đọc CAD, nêu điều đã biết rồi hỏi 2–3 nhóm quyết định bước tới, ví dụ: “File có hai vùng LED và ba pad nguồn. Hai vùng là hai kênh độc lập chung dương hay hai module nối với nhau? Số chip và dòng nguồn đang ghi cho từng vùng hay cả bộ? Khi đổi số chip, cần giữ nguyên vùng driver và cơ khí nào?”

Nếu chỉ xem mẫu/học cách vẽ thì ghi điểm chưa rõ, không buộc người dùng chốt hết sơ đồ của mọi bản lịch sử. Khi chuẩn bị thiết kế một board thật, mới giải quyết các mâu thuẫn ảnh hưởng công việc đó.
