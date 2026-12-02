Phân tích và thiết kế Lazada Voucher Check CLI

Mỗi voucher gồm mã voucher và giá trị tính bằng nghìn đồng. Lô lưu các voucher theo thứ tự phát. Khi khởi động, chương trình lấy bản sao lô mẫu gồm bảy voucher.

Chức năng 1 – Xem lô voucher

Chọn 1 để in toàn bộ theo thứ tự phát. Mỗi dòng có số thứ tự, mã và giá trị. Với lô mẫu, dòng cuối là Tổng: 7 voucher, giá trị 300k.

Chọn 2 rồi nhập k để xem tối đa k voucher gần nhất, mới nhất trước. Nếu k lớn hơn số voucher hiện có, chương trình in toàn bộ từ cuối về đầu. Nếu k không phải số nguyên dương, chương trình in Lỗi: Số voucher phải là số nguyên dương. Khi lô rỗng, chương trình in Lô voucher đang trống.

Chức năng 2 – Phát thêm voucher

Người dùng nhập mã và giá trị. Mã gồm đúng tám ký tự chữ hoặc số, bắt đầu bằng LZ. Chương trình bỏ khoảng trắng ở hai đầu và chấp nhận mã viết thường. Giá trị là một trong bốn số nguyên 10, 20, 50 hoặc 100, tính bằng nghìn đồng.

Voucher hợp lệ được thêm vào cuối lô dù mã đã xuất hiện. Ví dụ, nhập lz1x5w6d và 10 vào lô mẫu cho kết quả Đã phát LZ1X5W6D trị giá 10k. Lô có 8 voucher.

Mã sai cho thông báo Lỗi: Mã voucher phải có 8 ký tự chữ hoặc số, bắt đầu bằng LZ. Giá trị sai cho thông báo Lỗi: Giá trị phải là 10, 20, 50 hoặc 100 (nghìn đồng). Lô giữ nguyên sau mỗi lỗi.

Chức năng 3 – Kiểm tra mã trùng

Người dùng chọn giải pháp 1 hoặc 2. Mỗi mã xuất hiện từ hai lần được in một lần kèm số lần xuất hiện. Kết quả xếp theo mã tăng dần. Với lô mẫu, chương trình in Mã trùng: LZ3M9P0B (2 lần), LZ8K2Q1A (3 lần).

Nếu lô rỗng, chỉ có một voucher hoặc các mã đều khác nhau, chương trình in Không có mã trùng. Cả hai hàm đều giữ nguyên thứ tự và dữ liệu của lô.

Chức năng 4 – Đo so sánh hai giải pháp

Chọn mục 4 để chạy hai cách trên các lô giả lập có 1.000, 2.000 và 4.000 voucher. Chương trình dùng timeit để đo thời gian một lần gọi của từng giải pháp, đổi sang mili giây và in tỉ lệ so với cỡ lô liền trước. Việc tạo lô giả lập diễn ra trước khi tính giờ.

Chức năng 5 – Thoát

Chọn mục 5 để in Đã khóa lô voucher. Tạm biệt! và kết thúc.

Luồng chương trình

Khởi tạo lô mẫu rồi hiển thị menu chính. Đọc lựa chọn, hỏi dữ liệu cần thiết, gọi hàm nghiệp vụ và in kết quả. Khi nhập sai ở menu phụ, chương trình in Lựa chọn không hợp lệ. Khi nhập sai ở menu chính, chương trình in Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. Khi gặp lỗi dữ liệu, chương trình in thông báo tương ứng rồi quay lại menu chính. Vòng lặp kết thúc khi người dùng chọn thoát.

Giải pháp 1 – Dò cả lô để đếm từng mã

Ý tưởng là lấy danh sách mã theo thứ tự phát. Với mỗi vị trí, dùng index để tìm vị trí xuất hiện đầu tiên của mã. Nếu đang ở lần xuất hiện đầu, dùng count để đếm mã đó trên cả danh sách. Bước kiểm tra vị trí bảo đảm mỗi mã chỉ được đưa vào kết quả một lần.

Minh họa trên lô mẫu

LZ8K2Q1A → vị trí 1, 3, 7 → ghi 3 lần.

LZ3M9P0B → vị trí 2, 5 → ghi 2 lần.

LZ7T4R2C ở vị trí 4 và LZ1X5W6D ở vị trí 6 chỉ xuất hiện một lần nên bỏ qua. Sắp xếp hai kết quả thu được sẽ đưa LZ3M9P0B lên trước LZ8K2Q1A.

Mã giả của giải pháp 1

Tạo danh sách mã và danh sách kết quả rỗng.

Duyệt từng vị trí trong danh sách mã. Nếu vị trí này khác vị trí xuất hiện đầu tiên của mã, chuyển sang vị trí kế tiếp.

Đếm mã trong cả danh sách. Nếu số lần lớn hơn hoặc bằng hai, thêm cặp mã và số lần vào kết quả.

Sắp xếp kết quả theo mã tăng dần rồi trả về.

Giải pháp 2 – Sắp xếp bản sao mã rồi đếm theo nhóm

Ý tưởng là lấy các mã ra một danh sách mới và sắp xếp tăng dần. Sau khi sắp xếp, các mã giống nhau đứng liền nhau. Duyệt một lượt qua các nhóm liên tiếp để đếm số lần xuất hiện.

Minh họa trên lô mẫu

LZ1X5W6D → LZ3M9P0B, LZ3M9P0B → LZ7T4R2C → LZ8K2Q1A, LZ8K2Q1A, LZ8K2Q1A.

Độ dài bốn nhóm lần lượt là 1, 2, 1 và 3. Chỉ giữ nhóm LZ3M9P0B có hai lượt và nhóm LZ8K2Q1A có ba lượt.

Mã giả của giải pháp 2

Tạo danh sách mã đã sắp xếp tăng dần và danh sách kết quả rỗng.

Duyệt từng nhóm mã bằng nhau đứng liền nhau và đếm số phần tử của nhóm.

Nếu nhóm có ít nhất hai phần tử, thêm cặp mã và số lần vào kết quả. Trả kết quả theo thứ tự nhóm đã duyệt.

So sánh theo năm tiêu chí

Tiêu chí | Giải pháp 1 | Giải pháp 2

Tốc độ | O(n²) thời gian xấu nhất do nhiều lần dò danh sách | O(n log n) thời gian xấu nhất để sắp xếp và O(n) để đếm nhóm.

Bộ nhớ phụ | O(n) để lưu danh sách mã và vùng tạm khi sắp xếp kết quả | O(n) để lưu danh sách mã đã sắp xếp và vùng tạm của phép sắp xếp. Cả hai cách trả về O(d) phần tử kết quả với d là số mã trùng.

Độ dễ đọc | Dùng index và count quen thuộc, cần theo dõi điều kiện chỉ đếm lần đầu | Cần hiểu vì sao sắp xếp đưa mã giống nhau về cạnh nhau và cách groupby tạo nhóm.

Dễ bảo trì | Quy tắc bỏ qua lần lặp và việc đếm nằm trong cùng vòng duyệt | Phần sắp xếp tách khỏi phần đếm nhóm, nên có thể thay đổi cách lọc hoặc in kết quả độc lập.

Phù hợp bối cảnh | Dùng làm cách đối chiếu trên lô nhỏ | Dùng để kiểm tra lô lớn và giữ nguyên thứ tự phát của lô gốc.

Số đo thực tế

Máy đo chạy CPython 3.12.14 trên Windows 64 bit. Mỗi giá trị dưới đây là trung vị của bảy phép đo timeit, mỗi phép đo gọi giải pháp một lần. Tỉ lệ được tính so với cỡ lô liền trước.

n | Giải pháp 1 (ms) | Giải pháp 2 (ms)

1000 | 10,444 | 0,257

2000 | 41,411 (gấp 3,97 lần) | 0,534 (gấp 2,08 lần)

4000 | 162,623 (gấp 3,93 lần) | 0,973 (gấp 1,82 lần)

Khi n gấp đôi, thời gian của giải pháp 1 tăng gần bốn lần, phù hợp với độ phức tạp bậc hai. Giải pháp 2 tăng xấp xỉ hai lần ở ba cỡ lô đã đo. Độ phức tạp xấu nhất của giải pháp 2 vẫn là O(n log n) vì bước sắp xếp phụ thuộc vào thứ tự mã ban đầu.

Chọn giải pháp 2 cho lô 200.000 voucher. Trong bảy lần đo riêng trên lô giả lập cỡ này, thời gian trung vị là 86,61 ms và kết quả có 2.000 mã trùng. Số đo đạt yêu cầu xử lý trong hai giây.
