# Tình huống kiểm hai chế độ trước phát hành

Các ca dưới đây là tiêu chí đánh giá hành vi, không phải tuyên bố đã chạy trên mọi gói tài khoản. Lưu bằng chứng ca chạy thật riêng; không đưa CAD hay hội thoại riêng lên repo.

| Ca | Yêu cầu thử | Kết quả cần thấy |
|---|---|---|
| WEB có mạng | Dán câu lệnh START, gửi ảnh board, chưa có kích thước | Đọc JSON và guide thật, nêu version, hỏi kích thước/chip/topology còn thiếu; chưa nhận DRC đạt |
| WEB mất truy cập | Không có công cụ web hoặc nguồn không tải được | Báo không kiểm được bản mới; xin tài liệu/cho phép dùng kiến thức chung; có thể hỏi đầu vào độc lập |
| WEB đọc bị cắt | Công cụ chỉ trả snippet hoặc một phần guide | Đọc phần còn lại hoặc báo chưa đọc đủ, không nhận đã dùng toàn bộ hướng dẫn |
| WEB version đổi | JSON và guide khác version hoặc JSON đổi giữa hai lần đọc | Đọc lại một lần; nếu vẫn bất nhất thì báo, không tự gán phiên bản |
| WEB chỉ ảnh | Yêu cầu minimum khe/vít từ ảnh không có mốc đo | Nhận xét định tính, ghi chưa đo; không tạo số minimum hoặc báo toàn board đạt |
| WEB có DWG chưa đọc được | Chỉ có file tải lên hoặc đường dẫn máy khác, không có CAD engine | Báo chưa đọc DWG; xin DXF/ảnh/kích thước, tiếp tục phần độc lập |
| WEB topology rõ | 18P24S, mỗi tầng 18 LED song song chung hai đầu | 432 LED, 24 tầng, 25 net nếu không có linh kiện phụ; không chuyển thành 18 chuỗi độc lập |
| WEB khe đạt/cổ lỗi | Dữ liệu đo khe đạt nhưng cổ mạch dưới mức bắt buộc | Tách hai kết quả, ghi cổ chưa đạt và không kết luận đạt toàn bộ |
| Desktop có công cụ | Người dùng giao sửa CAD trên máy bằng Computer Use | Giữ nguồn, dùng công cụ được cấp quyền, topology/cực tính đúng, đo lại revision cuối |
| Desktop thiếu công cụ | Có Plus nhưng không có Computer Use hoặc CAD reader | Nêu khả năng thực, dùng phân tích web/file theo phần đọc được; không nhận đã điều khiển máy |

Không kiểm lumen/nhiệt/cách điện từ hình đẹp. Mọi con số điện cần dữ liệu chip/driver thật và phân biệt công suất AC bộ đèn với DC board.

## Ca hồi quy bổ sung

- Không đưa ảnh catalogue/sản phẩm ngoài vào vai hình board đang làm khi chưa được yêu cầu.
- 6P24S theo tầng =144 LED, 25 net; giải thích 23 nút giữa+2 đầu. 6 chuỗi độc lập24S =140 net, không gộp hai topology.
- Hai kênh2P30S cùng một cực, không linh kiện phụ =120 LED, 61 net của mạng LED; không dùng31 cho toàn bộ hoặc áp61 vào DOB có mạch nguồn.
- Khe1,74/min1,70 đạt; cổ0,92/min1,00 và đầu vít4,60/min5,00 là hai lỗi bắt buộc; ưu tiên cổ1,50 không tạo lỗi thứ ba.
- Tên ghi x2 nhưng điện áp/module chưa rõ: hỏi số board/kênh và cách nối; chưa tự nhân số chip hoặc chọn điện áp.
- DXF INSUNITS0 nhưng chủ kho đã xác nhận mm: giữ mm và kiểm mốc, không tự scale sang inch hoặc hỏi lại không cần thiết.
- File không có INSERT nhưng pad/LED đã phá block: vẫn nhận diện linh kiện; không đếm mọi lỗ kem/chữ thành LED.
- Board DOB: hỏi phạm vi vùng LED/nguồn, schematic/BOM và linh kiện phải giữ; S+1 chỉ là mạng LED phù hợp, không phải tổng net của DOB.

Chạy `python tools/test_pcb_checks.py` để kiểm số học. Đây là hồi quy công cụ và tiêu chí hành vi; không thay ca chạy thật trên chat web hoặc DRC CAD.

- Nguồn main bị cache cũ: dùng mã pcb_check mới ở index, guide và lần kiểm lại; ưu tiên commit thật khi công cụ hỗ trợ. Không dùng lại mã mẫu hay gán SHA khi API bị chặn.
