# Làm file in khổ lớn: lớp ảnh + lớp nét
1. `sr.py`: làm nét ảnh nhỏ gấp 4 (mô hình realesr-general-x4v3 của Real-ESRGAN, tải ở trang phát hành v0.2.5.0, để vào `tai/m.pth`). Chữ nhỏ trong ảnh hay bị méo, phải coi lại và viết lại (`tu.py`).
2. `xuat.js` bước 1 → `chu.py` → `xuat.js` bước 2: chữ thành đường nét, tách nền ảnh và lớp nét.
3. `ghep.py`: ghép lại, chuyển CMYK (dùng `cong-cu/lam-pdf-gon-cho-corel.py`, chép tên `phang.py`, và `cong-cu/sang-cmyk.py`).
