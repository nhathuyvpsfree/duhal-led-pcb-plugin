# Footprint và quy ước lớp

Người dùng cần cung cấp thư viện/footprint của dự án. Gói không chứa DWG/DXF footprint. Không suy kích thước, hãng hoặc cực tính chỉ từ tên package2835/5050.

Nếu dùng đúng thư viện DUHAL đã được chủ dự án xác nhận: tên tham khảo2835 là `OSRAM2835_V4`,5050 là `OSRAM_S8_5050_V3`. Tên OSRAM của block không chứng minh chip thực tế cùng hãng. Với thư viện khác phải đọc pad, dấu cực và datasheet riêng.

- Với LED hai pad trong thư viện được xác nhận: pad nhỏ thường A(+), pad lớn K(−); dùng dấu cực thật để đối chiếu. **Dấu + là dương**. Không áp quy tắc kích thước cho5050 hoặc LED có nhiều pad.
- Trong block OSRAM_S8_5050_V3 gốc chưa xoay đã được xác nhận: dấu+ và pad chữ nhật phía dưới làA; pad có bậc phía trên làK. Biến đổi cả cực theo phép xoay/lật, không đọc cực theo vị trí trên màn hình.
- Lấy hình thật của pad và khe cố định. Không dựng lại từ số làm tròn hoặc đổi footprint LED để tạo chỗ cho đường mạch. PLACE_OUTLINE có thể chỉ là bao bố trí, không phải thân chip thật.

|Lớp theo thư viện tham khảo|Ý nghĩa|
|---|---|
|TOP, đỏ|Đường bao/mảng đồng thật của mạch|
|SMTOP, xanh lá|Hình/cửa pad hàn để nhận diện A/K|
|OUTLINE, vàng|Biên board và các lỗ cơ khí|
|SPTOP_DRL, đỏ đậm|Lỗ khuôn kem hàn, không phải lỗ khoan vít|

STOP_DRL có thể là lỗi gõ của SPTOP_DRL; kiểm file và hỏi khi chưa rõ, không tự đổi tên lớp. File dùng GLOBAL_LAYER/CU/DONG phải đọc hình để xác định chức năng. Màu có thể bị override.

## Khi file tham khảo dùng footprint khác

File cũ có thể dùng block đời khác, scale âm/lật hoặc đã phá block hoàn toàn. Đọc hình pad/dấu cực và phép biến đổi thật; hỏi giữ footprint hiện hành hay đổi sang bản chuẩn đích. Không thay footprint cũ chỉ dựa vào tên package. Với 5050, xác nhận số pad/die, điện áp thực và cực tính; số cửa SPTOP_DRL trên mỗi pad có thể nhiều hơn một.

Không đếm hình chữ/logo, PLACE_OUTLINE, cửa mask hoặc aperture kem thành LED. SMTOP/TOP có thể chứa chữ và đối tượng không thuộc footprint; GLOBAL_LAYER/lớp0 có thể chứa cơ khí. Lớp TOP đang có chữ/SPLINE/biên hở cần được hiểu trước khi tính đồng, không tự chuyển lớp/đóng biên rồi xem là nguyên bản.

## Pad nguồn

Phân biệt kích thước toàn footprint, mảng đồng TOP, từng cửa hàn SMTOP và lỗ kem. Với yêu cầu4×6 mm, hỏi rõ là toàn footprint hay mỗi ô, một ô liền hay hai ô trên–dưới. Ví dụ toàn footprint4×6 có thể chứa hai ô4×1,5; không tự coi mỗi ô là4×6.

Giữ nguyên footprint LED khi chỉnh pad nguồn. Thu pad nguồn không đồng dạng có thể làm tròn kem thành ellipse; phần stencil chưa xác nhận phải ghi chưa phát hành. Dời chip bằng biến đổi cứng, không warp bóp méo pad theo hướng kính. Kiểm lại hình footprint và net sau mọi thay đổi.
