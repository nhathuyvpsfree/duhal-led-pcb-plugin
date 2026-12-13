# Cách mắc LED: hỏi, tính và thể hiện đúng

Đọc khi cần xác định, đề xuất hoặc thay đổi cách mắc. Không lấy cấu hình board mẫu làm mặc định. Mục tiêu là sơ đồ điện rõ trước khi vẽ đường đồng.

## Các cách cần phân biệt

| Cách mắc | Mô tả cần xác nhận | Ảnh hưởng tới layout |
|---|---|---|
| Nối tiếp | Một đường dòng qua S LED; P=1 | K chip trước tới A chip sau; hai đầu nguồn ở hai đầu chuỗi |
| Song song | P LED chung cả A và K; S=1 | Hai thanh/net chung cho P chip |
| S tầng nối tiếp, mỗi tầng P LED song song | Mỗi tầng có P anode chung một net và P cathode chung net kế tiếp | Phải nối chung cả hai phía trong mọi tầng, rồi nối K tầng trước với A tầng sau |
| P chuỗi song song, mỗi chuỗi S LED nối tiếp | Các chuỗi chỉ chung đầu nguồn và cuối nguồn; các nút giữa của từng chuỗi tách biệt | Không nối chéo các nút giữa dù hình dáng giống mạch theo tầng |
| Nhiều cụm/kênh | x2/x3, nhiều màu, nhiều driver hoặc nhiều vùng điều khiển | Mỗi cụm có sơ đồ và ngõ nguồn riêng hoặc cực chung đã xác định |

Hai mạch hỗn hợp ở giữa có thể cùng P×S LED và cùng điện áp/dòng danh định lý tưởng nhưng khác các nút nối, cách chia dòng và hành vi khi có lỗi. Chỉ nhãn “2P30S” hoặc “x2” chưa đủ nếu người dùng chưa nói kiểu nối các nút giữa.

Nếu chưa rõ, hỏi ngắn:

> “Bạn muốn S tầng nối tiếp, mỗi tầng P LED song song **chung cả A và K**, hay P chuỗi S LED độc lập **chỉ chung đầu/cuối**?”

Khi người dùng đã nói rõ “mỗi tầng… chung hai đầu”, dùng đúng kiểu tầng, không hỏi lại. Với mạch cũ, chỉ kết luận kiểu mắc sau khi kiểm liên thông thực; chữ/ảnh là gợi ý để đối chiếu.

## Ví dụ cùng 2P3S để tránh nhầm

**Kiểu tầng:**

`+ → [D1 // D2] → [D3 // D4] → [D5 // D6] → −`

Mỗi cặp dùng chung hai đầu. Có4 net đồng khi chưa thêm linh kiện phụ.

**Kiểu chuỗi:**

```text
+ → D1 → D2 → D3 → −
+ → D4 → D5 → D6 → −
```

Hai chuỗi chỉ chung + và −; hai cặp nút giữa không nối với nhau. Không chuyển kiểu chỉ bằng gán lại nhãn trên hình.

## Những câu hỏi điện cần chọn theo tình huống

- Đã có P/S cố định hay cần đề xuất? Tổng số LED là cố định hay có thể thay? Ưu tiên giữ S, giữ P, giữ điện áp hay giữ công suất?
- Cách mắc theo tầng hay theo chuỗi độc lập? Có điện trở/linh kiện cân bằng dòng hay thành phần phụ đã được chỉ định không?
- Có bao nhiêu màu/kênh; P/S và số chip **mỗi kênh** là bao nhiêu? Có thể bật riêng, bật cùng hay chỉ luân phiên?
- Dùng chung +, chung − hay mỗi kênh hai đầu riêng? Bao nhiêu driver/output? Pad nào tương ứng kênh nào?
- Driver CC/CV, dải điện áp, dòng cài, giới hạn công suất và điện áp lớn nhất là gì? Chip có Vf/dòng thích hợp không?
- Đang sửa board: giữ toàn bộ cách mắc cũ hay chuyển kiểu? Có được thêm/chuyển ngõ nguồn hoặc linh kiện phụ không?

Không hỏi lại giá trị có sẵn. Nếu cần đề xuất, giải thích lựa chọn từ chip/driver và vùng bố trí hiện tại, không yêu cầu người dùng tự biết P/S trước.

## Tính sơ bộ và chọn phương án

Một kênh đều P×S chip:

- N=P×S.
- Uboard≈S×Vf tại dòng và nhiệt đang xét.
- Với driver dòng không đổi: ILED≈Iout/P nếu chia dòng đều.
- Nếu biết công suất **DC board**: Iout≈PDC/Uboard, PLED≈PDC/N.

Đối chiếu dải Vf nóng/lạnh, dải tải driver, dòng từng chip và công suất driver. Các maxV/maxI/maxW trên nhãn không nhất thiết đồng thời đạt được. PAC bộ đèn không bằng PDC board; không lấy150/200W hoặc216V từ ví dụ cũ để tính board mới. Giá trị chia dòng đều chỉ là giả thiết; không tự chứng minh từng chip an toàn hoặc mọi nhánh cân dòng.

Đề xuất vài phương án phù hợp yêu cầu khi có ích, nêu số chip, điện áp dự kiến, dòng tổng/từng chip, lợi/hạn chế bố trí và dữ liệu còn thiếu. Nếu phải thêm linh kiện cân bằng/driver khác, trình bày như thay đổi cần quyết định; không tự thêm ngoài phạm vi. Tăng P tại cùng công suất không đồng nghĩa quang thông tăng theo số chip; cần dữ liệu LED và nhiệt/quang khi nhiệm vụ yêu cầu tính lumen.

## Nhiều màu và nhiều kênh

Lập bảng riêng: tên kênh/màu, N/P/S, A/K chung hay riêng, pad và driver. Tính tổng N bằng tổng từng kênh, không gộp các màu thành một tầng nếu không được yêu cầu. Không tự nối chung các output driver độc lập chỉ vì các nhãn điện áp giống nhau.

Kiểm các trạng thái người dùng yêu cầu: bật kênh1 chỉ nhóm1 sáng; bật kênh2 chỉ nhóm2 sáng; bật cả hai thì cả hai sáng nếu thiết kế hỗ trợ. Không suy “cấp pad vàng” luôn là cấp dương: xác định nguồn tham chiếu và cực thực trước.

## Netlist để đi mạch và kiểm tra

Đếm nút điện sau khi hợp các đầu cùng net, không đếm số pad, số thanh biên TOP hay số polyline. Với kiểu tầng đơn thuần: S+1 = (S−1 nút giữa) + 2 đầu nguồn. Ví dụ 24 tầng: 23+2=25; cách khác là 2×24 đầu tầng trừ 23 cặp nối chung =25. Mỗi nút giữa chính là K tầng k và A tầng k+1. Với P chuỗi S LED độc lập chỉ chung đầu/cuối, có 2+P×(S−1) net, không phải S+1 khi P>1 và S>1.

Với C kênh giống nhau, mỗi kênh S tầng, không có linh kiện phụ: hai đầu riêng thì C×(S+1); chỉ chung một cực thì C×S+1; chung cả hai đầu thì 2+C×(S−1). Chỉ áp khi cách nối giữa kênh đã rõ; không tự nối chung output của driver độc lập. Sơ đồ DOB, linh kiện phụ hoặc các kênh không đều phải đếm theo schematic thật.

Muốn kiểm số học có thể dùng [pcb_checks.py](../scripts/pcb_checks.py). JSON cần khai rõ `arrangement: parallel-stages` hoặc `parallel-strings`, P, S, số kênh và cực chung. Kết quả chỉ tính mạng LED lý tưởng, không khẳng định topology/liên thông đã đúng trên CAD.


Với kiểu tầng, đặt S+1 net n0…nS; tầng s có P LED từ n(s−1) sang ns. Nguồn+ ở n0, nguồn− ở nS. Tên net không được trùng nghĩa giữa các kênh riêng, trừ net cực chung đã chốt.

Với kiểu chuỗi, nút giữa phải mang cả số chuỗi và vị trí; chỉ nối chung hai đầu được yêu cầu. Với mạch có linh kiện phụ, sinh netlist theo sơ đồ thực, không dùng S+1 làm tổng net bắt buộc.

Trước bàn giao: đối chiếu mỗi LED/cực với đúng net, đủ số LED từng tầng/chuỗi/kênh, mọi net phải liên thông theo sơ đồ, không chập khác net, pad nguồn và nhãn đúng cực. Hình minh họa cần làm rõ cách mắc; nét nối trên ảnh không thay thế kiểm liên thông CAD.
