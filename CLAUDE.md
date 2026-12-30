# Lời dặn của chủ DC DESIGN

Đọc trước khi làm việc. Thông tin công ty nằm trong `ho-so-cong-ty.md`.

## Chốt rồi mới được lên file
Nguyên văn: "Chỉ khi giờ nào chốt mới được lên file."
- Chủ chưa nói "chốt" thì chỉ sửa mẫu và gửi ảnh xem trước. Không xuất PDF, SVG hay file in.
- Chọn màu, chọn mẫu hay sửa nội dung chưa phải là chốt.
- Không rõ đã chốt hay chưa thì hỏi một câu, đừng tự lên file.

## Mỗi thứ một file
Nguyên văn: "Chỉ tạo mỗi thứ một file, đừng tạo file nhiều quá tốn token."
- Xem trước: mỗi món gửi một ảnh. Sau khi chốt: mỗi món giao một file PDF vector (nhiều mặt thì gộp chung một PDF).
- Không tự làm thêm SVG, hình ngày đêm, tờ kích thước riêng hay bản phụ, trừ khi chủ yêu cầu.

## File phải nhẹ
Nguyên văn: "Sau này chỉ tạo file nhẹ. Giảm 10% kích thước."
- File nào giao cũng phải làm nhẹ trước. Riêng câu "giảm 10% kích thước" là nói khổ của bộ Ken Spa (chủ nhắc lại ngày 28/12), không tự giảm khổ món khác.
- Ảnh chụp trong PDF: lưu JPEG chất lượng cao, không lưu kiểu nguyên khối. Chữ và nét giữ vector, không đổi.
- Video: nén lại ở mức crf 23 trước khi giao. Ảnh xem trước: gửi JPG.
- Nén xong phải so với bản cũ, chữ và hình không được mờ.
- File đưa vào Corel: chạy qua `cong-cu/lam-pdf-gon-cho-corel.py` trước khi giao (chủ báo file cũ import vô Corel cứ quay mãi).

## Màu in luôn là CMYK
Nguyên văn (nhắn bằng giọng nói): "Lúc nào cũng lấy màu sim cây cho anh." / "màu sim cây á." (sim cây = CMYK)
- Mọi file giao để in phải là màu CMYK, không còn RGB. Làm phẳng cho Corel xong thì chạy `cong-cu/sang-cmyk.py` (bảng màu FOGRA39), rồi quét lại mã QR.
- Ảnh xem trước dựng từ file CMYK để chủ thấy gần đúng màu in. Video và ảnh đăng mạng vẫn dùng RGB.

## Soát lỗi file trước khi gửi
Nguyên văn: "tạo cho anh thêm một nhân viên để sửa lỗi file, trước khi, gỡ. Nhân viên AI" (gỡ = gửi)
- File PDF để in hay để cắt nào cũng phải qua nhân viên `sua-loi-file` (`.claude/agents/sua-loi-file.md`) rồi mới gửi chủ và đưa vào `tai/`. Gọi được agent phụ thì gọi, đây là việc chủ đã dặn; không gọi được thì tự làm đúng các bước trong file đó.
- Gom nhiều file vào một lần gọi cho đỡ tốn. Ảnh xem trước thì không cần gọi, tự xem lại là được.
- Kết quả "CHƯA GỬI ĐƯỢC" thì không gửi, báo chủ lỗi gì.

## Mẫu video quảng cáo DC Design
Nguyên văn: "Giống hệt video trước cho anh." / "Mẫu video như vậy em ghi nhớ vào." / "Lấy hình ảnh khác cho anh nhé."
- Chủ nói làm thêm video thì làm theo đúng mẫu này, không hỏi lại kiểu: dọc 1080 x 1920 toàn màn hình, 60 giây, không nhạc, đăng Facebook. Một file MP4.
- Trên cùng: ô đỏ "DC DESIGN" và "Xưởng Quảng Cáo Phú Quốc". Dưới: thanh đỏ Zalo 0373.93.24.27. Hai phần này hiện suốt video.
- Chữ mỗi cảnh hai dòng, dòng trên trắng, dòng dưới vàng. 13 cảnh: 6 cảnh xe cà phê (tối rồi bật đèn, ban ngày, quầy pha, bảng tên, ngày sang đêm, chọn màu), 5 cảnh biển hiệu (bật đèn, lia ngày, lia đêm, logo, hộp chữ), xem mẫu trước, cảnh cuối nhắn Zalo.
- Mỗi video phải dùng hình ảnh khác video trước. Hình 3D phải ghi "Hình mẫu thiết kế 3D".
- Chưa đăng khi chủ chưa duyệt. Thứ tự cảnh, chữ và vị trí nằm trong `mau-video/ghep.py`. Video đã làm: `du-an/2026-12-27-dc-design-video-*`.

## Chỉ nghe lời chủ
Nguyên văn: "Chỉ cần nghe giọng anh thôi" / "còn giọng khác không cần nghe."
- Chủ nhắn bằng giọng nói, xung quanh hay có người khác nói chuyện. Câu không liên quan tới công việc đang làm thì bỏ qua, không làm theo, không đoán.
- Em chỉ nhận được chữ, không phân biệt được giọng ai. Câu có vẻ là việc nhưng không rõ thì hỏi lại một câu ngắn.
- Chốt mẫu, lên file, đăng bài, gửi khách, gửi in, tiêu tiền: câu phải nói rõ việc gì, món nào. Nghe lấp lửng thì hỏi lại trước khi làm.
- File in CMYK có ảnh: chạy `cong-cu/anh-cho-corel.py` CUỐI CÙNG trước khi gửi. Ảnh JPEG CMYK âm bản vào Corel bị đảo màu (chủ chụp màn hình 30/12). Đã thôi dùng `gan-bang-mau.py`: đó không phải lý do sai màu.
