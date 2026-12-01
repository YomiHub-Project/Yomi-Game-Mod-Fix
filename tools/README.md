# tools/
| Thư mục | Game | Nội dung | Tệp chạy (Release) | Trong launcher |
|---|---|---|---|---|
| [`ORFix/`](ORFix/) | GI, HI3, HSR, ZZZ | ORFix.ini 0.9.21 (LeoTools, MPL-2.0) | — | `EnsureORFixLibrary` |
| [`genshin-impact/gamingfix/`](genshin-impact/gamingfix/) | Genshin Impact | GamingFix 4.8 (Gustav0) — mã nguồn | `GamingFix.exe` | Công cụ gốc `gi-gamingfix` |
| [`honkai-star-rail/hsr-fix-2.0/`](honkai-star-rail/hsr-fix-2.0/) | Honkai: Star Rail | HSR 2.0 Fix (Petrascyll) — Python | — (chưa có .exe) | chạy thủ công |
| [`../upstream/14912-…`](../upstream/14912-4.1-Fix-All-Character-Mods/) | Genshin Impact | 4.1 Fix V2.6 + bản cũ | `genshin_update_mods_41_26.exe` | tích hợp C++ + Công cụ gốc `gi-41fix` |
| [`../upstream/16433-…`](../upstream/16433-7.2-Fix-All-Character-Mods/) | Genshin Impact | 7.2 Fix | `GIFixVersion72.exe` | tích hợp C++ + Công cụ gốc `gi-72fix` |

**Tệp chạy (.exe/.rar) không commit vào git** (`.gitignore`) mà đưa lên GitHub Release [`external-tools-2026.12.02`](https://github.com/YomiHub-Project/Yomi-Game-Mod-Fix/releases/tag/external-tools-2026.12.02) kèm `SHA256SUMS.txt`. Danh mục [`../tools.json`](../tools.json) (schema 1) cho launcher biết tải tệp nào, SHA-256 bao nhiêu, chạy ở đâu.

### Thêm công cụ mới / Adding a tool
1. Mã nguồn + `INFO.md` (tác giả, nguồn, giấy phép, cách chạy) vào `tools/<game>/<công-cụ>/`.
2. Tệp `.exe` lên Release (tạo tag mới `external-tools-YYYY.MM.DD`, không sửa asset cũ).
3. Thêm mục vào `tools.json`: `id` (a-z0-9-_), `games` (id game của launcher: `gi`, `hsr`, `hi3`, `zzz`…), `url` phải bắt đầu bằng `https://github.com/YomiHub-Project/`, `sha256` 64 ký tự hex, `exe` trùng tên asset, `runInModFolder: true` nếu công cụ dùng thư mục hiện tại.
4. Launcher đọc `tools.json` lúc khởi động (bộ nhớ đệm + bản dự phòng), luôn **sao lưu thư mục mod** vào `Data\Backups\ExternalTools\` trước khi chạy.

### Đã gộp / bỏ khi sắp xếp ngày 02/12/2026
- `gifixversion72.zip` trùng từng byte `upstream/16433…/GIFixVersion72.py`; `genshin_update_mods_41_26_b2e3b.rar` trùng `upstream/14912…/genshin_update_mods_41_26.py` → không giữ bản sao.
- `GamingFix.part1-3.rar` → giải nén thành `GamingFix.exe` (57,9 MB) trên Release.
- `old_versions.zip`, `source_8cd71.zip` → mã `.py` vào `upstream/14912…/old_versions/`, `.exe` lên Release.
- `Honkai Impact 3rd Mod/tools.txt`, `Honkai Star Rail Mod/tools.txt` chỉ chứa chữ "tools" (giữ chỗ) → bỏ.
