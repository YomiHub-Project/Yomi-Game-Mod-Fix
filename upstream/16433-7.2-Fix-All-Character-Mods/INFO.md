# 7.2 Fix All Character Mods! — GameBanana 16433
- Tác giả: Gustav0, LeoTorreZ, SilentNightSound · https://gamebanana.com/tools/16433 · Giấy phép: CC BY-NC-ND 4.0
- Tệp gốc: `gifixversion72.zip` (23 852 B, "Source code" v7.2) → `GIFixVersion72.py` (4 928 dòng). Tải 29/11/2026 bằng trình duyệt Cốc Cốc trên máy chủ dự án.
- Bản Yomi (0.0.7): `ModFixKind::Gi72` — `RunGi72` trong [`src/gbtools.cpp`](../../src/gbtools.cpp), bảng [`src/gi72_table.inc`](../../src/gi72_table.inc)
  sinh tự động: 4.1 (190 cặp), 4.3 (284), 4.4–4.7 (57), 5.4 (7), 7.2 (10) + 7 bảng ánh xạ lại vertex group (Amber, Mona, Ningguang, Diluc, Xiao, Venti, Barbara).
- Đối chiếu với bản Python (harness Linux): tệp `*blend*.buf` sau ánh xạ **giống hệt từng byte**; `.ini` giống, Yomi so khớp hash không phân biệt hoa/thường
  (bản gốc bỏ sót hash viết HOA). Khác biệt an toàn: một lô sao lưu chung cho `.ini` + `.buf` (Hoàn tác khôi phục cả hai), ánh xạ VG mỗi thư mục chỉ 1 lần
  (`_yomi_gi72_remap.txt`), không chạy trên cả thư mục Mods.
- Quyền dùng: Chủ dự án Yomi-Project xác nhận ngày 29/11/2026 rằng tác giả đã cho phép sửa đổi và tích hợp. Bản quyền thuộc tác giả gốc.
