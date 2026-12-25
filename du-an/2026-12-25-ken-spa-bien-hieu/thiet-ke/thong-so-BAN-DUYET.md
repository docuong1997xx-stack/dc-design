# Thông số 5 mẫu biển Ken Spa (BẢN DUYỆT, chưa dùng để cắt)

Lưu ý: chủ có gửi card "San Spa" cùng số điện thoại. Tên trên biển đang ghi Ken Spa theo brief, [CẦN KHÁCH XÁC NHẬN: tên là Ken Spa hay San Spa] trước khi làm tiếp.

**Cập nhật: nền cả 5 mẫu là alu EV2019, chữ trắng FS425, tên là KEN SPA. Bảng màu nền bên dưới là bản cũ, xem `00-brief.md`.**

File SVG và PDF vẽ tỷ lệ 1:10, khổ 500 x 60 mm. Số đo dưới đây là mm ngoài đời.

## Chủ đã chốt
- Khổ biển 5000 x 600. Nền alu, mẫu nào cũng có viền nổi 40 khỏi mặt nền. Mẫu 1 nền kem sữa.
- Mặt trong viền là mica có đèn phía sau, hắt sáng vào nền và chữ.
- KEN SPA: chữ nổi, mặt mica vàng, hông uốn formex, nổi 50, có LED sáng mặt.
- Chữ dịch vụ và số điện thoại: mặt mica, bồi formex dày 8, không đèn. Mica bóng hơn alu.
- Số điện thoại 0902 277 515.

## Mã vật liệu
Alu: Alcorest dòng EV20, chủ đã chốt chỉ dùng dòng này. Theo trang đại lý, EV20 là dòng dùng trong nhà; biển treo ngoài trời nên hỏi xưởng về độ bền màu. Mica: Đài Loan FS, chủ đã chốt.
EV2020 nâu cà phê là màu thường, không phải màu ánh kim. Ảnh phối cảnh có thể cho mảng nâu hơi bóng hơn thật.

| Mẫu | Nền alu | Viền alu | Mặt chữ KEN SPA | Mặt chữ nhỏ (bồi formex 8) | Đế quanh chữ tên |
|---|---|---|---|---|---|
| 1 | EV2003 trắng sữa (có đại lý ghi trắng kem) #F3EDDC | EV2020 nâu cà phê #5C3B28 | mica FS235 vàng đậm #F2A900 | mica FS814 nâu đục #54321F | màu EV2020, loe 11 mỗi bên |
| 2 | EV2016 đen #17181A | EV2005 vàng nhũ #C39B4E | mica FS235 vàng đậm | mica FS425 trắng sữa #F6F5F0 | không |
| 3 | EV2007 xanh tím #22285C | EV2001 nhũ bạc #B4B8BB | mica FS235 vàng đậm | mica FS425 trắng sữa | không |
| 4 | EV2020 nâu cà phê #5C3B28 | EV2005 vàng nhũ #C39B4E | mica FS235 vàng đậm | mica FS425 trắng sữa | không |
| 5 | EV2010 đỏ #B5161B | EV2003 trắng sữa #F3EDDC | mica FS235 vàng đậm | mica FS425 trắng sữa (cả biểu tượng) | màu EV2003, loe 10 mỗi bên |

- Tên màu lấy từ trang đại lý, phải đối chiếu bảng màu thật của hãng xưởng đang dùng. Mã HEX chỉ để xem trên màn hình.
- Hông formex của KEN SPA: sơn màu nâu đậm (#4A2917), không phải màu có sẵn của formex.
- Mica vàng: nhạt hơn thì FS215, ngả cam thì FS226. Thử đèn sau miếng mica trước khi cắt.
- Đế quanh chữ tên ở mẫu 1 và 5 để chữ vàng tách khỏi nền; phối cảnh vẽ đế dày 8.

## Mặt cắt viền (đội đề xuất, trừ độ nổi 40)
Từ mép ngoài vào: thân viền rộng 37, tiếp đến dải mica trắng sữa dày 3 dựng đứng ở mặt trong. Tổng bản rộng 40, độ nổi 40.
LED dây ánh sáng ấm nằm trong lòng viền, chiếu qua dải mica vào phía chữ. Mặt trước và mặt ngoài viền kín sáng.
Nhìn thẳng chỉ thấy cạnh mica 3, nên nhóm `mica-hat-sang` trong SVG là một đường rất mảnh. Dải mica thật rộng 40 theo chiều nổi.
KEN SPA cao hơn mặt viền 10.

## Chữ từng mẫu

| Mẫu | Font tên | Chữ hoa của tên cao | Nét mảnh nhất chữ LED | Chữ dịch vụ cao / nét mảnh nhất | Số điện thoại cao / nét mảnh nhất | Font chữ nhỏ |
|---|---|---|---|---|---|---|
| 1 | Philosopher Bold, làm dày 2 mỗi bên | 340 | 24 | 109 / 17 | 187 / 32 | Montserrat |
| 2 | Fraunces Bold | 337 | 25 | 111 / 18 | 116 / 20 | Josefin Sans |
| 3 | Lexend Bold | 330 | 63 | 100 / 15 | 168 / 25 | Lexend |
| 4 | Sansita Swashed Bold, làm dày 4 mỗi bên | 326 | 30 | 122 / 17 | 204 / 29 | Quicksand |
| 5 | Comfortaa Bold, làm dày 4 mỗi bên | 320 | 39 | 101 / 15 | 183 / 19 | Be Vietnam Pro |

- Nét mảnh nhất đo bằng máy trên hình chữ, làm tròn đến 1 mm. Chữ LED của cả 5 mẫu đều trên 20.
- Mọi font đều theo giấy phép mở SIL Open Font License, có đủ chữ tiếng Việt. Chữ trong file đã chuyển thành nét.
- Mẫu 2 xuống dòng giữa SALON và NAIL nên bỏ một dấu chấm ở chỗ đó.
- Mẫu 5: viền bo góc ngoài R110; biểu tượng hàng mi/cánh hoa 600 x 320, là đề xuất của đội.

## Nhóm trong file SVG
`nen-alu`, `vien`, `mica-hat-sang`, `chu-ten` (bên trong có `mat-mica-vang`; mẫu 1 thêm `de-vien-nau`, mẫu 5 thêm `de-vien-kem`), `chu-dich-vu`, `dai-lien-he` (số điện thoại), `vach-trang-tri` (mẫu 1, 2), `bieu-tuong` (mẫu 5). File giữ màu phẳng.

## Địa chỉ
Biển chưa có địa chỉ vì chưa nhận được. Nếu thêm:
- Mẫu 1, 3, 4, 5: thành dòng thứ ba trong khối chữ nhỏ, phải thu số điện thoại lại, chữ địa chỉ cao khoảng 60.
- Mẫu 2: đặt giữa hai vạch, ngay dưới số điện thoại.
- Địa chỉ dài thì nên dán decal lên kính cửa, để chữ trên biển vẫn to.

## Cần xác nhận
- [CẦN KHÁCH XÁC NHẬN: chọn mẫu số mấy]
- [CẦN KHÁCH XÁC NHẬN: dòng dịch vụ "HAIR SALON • NAIL • MI", nhất là chữ NAIL và MI]
- [CẦN KHÁCH XÁC NHẬN: cách hiểu tên là Ken Spa, mặt mica vàng, hông formex, nổi 50]
- [CẦN KHÁCH XÁC NHẬN: xưởng có đủ các mã alu EV20 và mica FS trong bảng không]
- [CẦN KHÁCH XÁC NHẬN: bản rộng viền 40, màu viền, màu nền mẫu 2 đến 5]
- [CẦN KHÁCH XÁC NHẬN: màu sơn hông formex; đế quanh chữ ở mẫu 1 và 5]
- [CẦN KHÁCH XÁC NHẬN: địa chỉ; logo và ảnh mặt tiền nếu có]
- Thợ xem lại trước khi cắt: chỗ đặt nguồn, đường dây, cách ghép biển dài 5 m, chỗ thoát nước.

Ảnh phối cảnh là hình dựng minh họa trên mặt tiền giả định, không phải mặt tiền thật của tiệm.
