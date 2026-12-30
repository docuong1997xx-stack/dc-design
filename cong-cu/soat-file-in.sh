#!/bin/bash
# Soat moi file truoc khi giao: mo bang phan mem thu hai (poppler) xem co loi cau truc, con phong chu khong.
# Sau do van phai mo anh phong to ra xem bang mat (bong chu, dau, mep giay). Dung: bash cong-cu/soat-file-in.sh tai/*.pdf
for f in "$@"; do t=$(mktemp -d); e=$(pdftocairo -png -scale-to 300 "$f" $t/a 2>&1 | head -1); n=$(pdffonts "$f" 2>/dev/null | tail -n +3 | wc -l); k=$(pdfinfo "$f" 2>/dev/null | awk '/Page size/{printf "%.0fx%.0f mm",$3*25.4/72,$5*25.4/72}'); echo "$(basename "$f"): $k, phong $n, ${e:-mo sach}"; rm -r $t; done
