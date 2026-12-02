# GamingFix (4.8) — Genshin Impact
- Tác giả / Author: **Gustav0** (AGMG Discord) · tệp chạy `GamingFix.exe` v1.0.0.0 (PyInstaller, kèm `texconv.exe` của Microsoft DirectXTex, MIT)
- Việc làm / What it does: chỉ cho mod nhân vật **Gaming** — đổi 3 hash cũ → mới, dời `ps-t1→ps-t2`, `ps-t2→ps-t3`, thêm `ps-t1 = null` sau NormalMap, đổi NormalMap `.dds` → `.png` chỉnh màu (128, 98, 128) rồi **xoá `.dds` gốc**; đánh dấu `;updated 4.8 gaming` để không chạy lại.
- Chạy trong **thư mục mod** (dùng `os.getcwd()`), chờ phím Enter ở cuối. Tuỳ chọn `--nobackup` (không dùng trong Yomi).
- Trong Yomi-Game Mod Launcher 0.0.9: trang game Genshin → *Công cụ sửa mod* → **Công cụ gốc (chạy trong thư mục mod)** → tải `GamingFix.exe` từ Release [`external-tools-2026.12.02`](https://github.com/YomiHub-Project/Yomi-Game-Mod-Fix/releases/tag/external-tools-2026.12.02), kiểm tra SHA-256, **sao lưu cả thư mục mod** rồi mới chạy.
- Thư mục này chỉ chứa mã nguồn (`GamingFix.py`, `.spec`, `manifest.xml`, `version_info.txt`); `texconv.exe` và bản build nằm trong Release (`GamingFix_source_with_texconv.zip`, `GamingFix.exe`).
- SHA-256 `GamingFix.exe`: `6d7b6767109c2c9f52c151f56e4695a553cbb99e29f83fb69e4658f568165811`
- Bản quyền: `© AGMG. All rights reserved.` (theo `version_info.txt`). Chủ dự án Yomi-Project xác nhận ngày 02/12/2026 rằng đã được phép phân phối lại và tích hợp vào Yomi-Game Mod Launcher / Yomi-Game-Mod-Fix; bản quyền vẫn thuộc tác giả gốc.
