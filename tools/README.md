# Công cụ gốc / Original tools

Các tệp tải lên trong thư mục này đang được rà soát nguồn gốc và quyền phân phối; không coi việc có tệp là xác nhận tính an toàn, khả năng chạy hoặc tương thích với phiên bản game hiện tại. Sao lưu mod trước khi dùng công cụ sửa đổi tệp. Xem hướng dẫn và điều khoản của tác giả tại nguồn gốc.

The uploaded files are under provenance and redistribution review; their presence does not establish safety, functionality or compatibility with current game versions. Back up mods before using file-modifying tools and review the upstream instructions and terms.

| Công cụ / Tool | Game | Thư mục làm việc / Working directory | Trong Yomi / Yomi status |
|---|---|---|---|
| [GaMing 4.8 Shameless Fix](https://gamebanana.com/mods/529058) — Gustav0 | Genshin Impact | Bản Python tải lên dùng `os.getcwd()`; chọn thư mục chứa mod. / Uploaded Python uses the current directory; select the mod directory. | Công cụ gốc riêng; chưa xác minh tích hợp hoặc exe. / External tool; integration and executable unverified. |
| [Another 2.0 Fix Script](https://gamebanana.com/tools/16203) — Petrascyll | Honkai: Star Rail | Python dùng `os.getcwd()`; chọn thư mục chứa mod. / Python uses the current directory; select the mod directory. | Công cụ gốc riêng; ZIP tải lên chỉ chứa Python, không có exe. / External tool; uploaded ZIP contains Python only, no executable. |
| [4.1 Fix All Character Mods](https://gamebanana.com/tools/14912) — SilentNightSound, LeoMods và cộng tác viên | Genshin Impact | Theo hướng dẫn tác giả, chạy bản gốc từ thư mục mod. / Upstream instructs users to run the original in the mod folder. | Yomi có bản tích hợp Gi41; các bản gốc trong `tools/` chưa được xác minh phiên bản exe. / Gi41 is integrated; uploaded executable versions unverified. |
| [7.2 Fix All Character Mods](https://gamebanana.com/tools/16433) — Gustav0, LeoTorreZ, SilentNightSound và cộng tác viên | Genshin Impact | Theo hướng dẫn tác giả, chạy bản gốc từ thư mục mod. / Upstream instructs users to run the original in the mod folder. | Yomi có bản tích hợp Gi72; exe tải lên chưa được kiểm thử. / Gi72 is integrated; uploaded executable has not been tested. |
| [ORFix.ini](ORFix/) — leotorrez và cộng đồng AGMG | Game dùng 3Dmigoto phù hợp / Compatible 3Dmigoto games | Tệp cấu hình, không phải exe. / Configuration file, not an executable. | Được Yomi hỗ trợ; xem README trong thư mục. / Supported by Yomi; see its README. |

GameBanana ghi giấy phép [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/) cho bốn trang fix trên. Phải kiểm tra điều kiện phi thương mại, không phân phối bản chuyển thể, ghi công và các quyền riêng của từng tệp trước khi tái phân phối; giấy phép trang chưa chứng minh tệp tải lên khớp tệp gốc. `texconv.exe` được mã GamingFix tham chiếu tới [Microsoft DirectXTex](https://github.com/microsoft/DirectXTex); cần xác minh nguồn, giấy phép và các điều khoản nhị phân riêng.

The four fix pages list CC BY-NC-ND 4.0. Check noncommercial, no-derivatives, attribution and file-specific permissions before redistribution; a page license does not establish that an uploaded file matches the original. GamingFix references Microsoft DirectXTex `texconv.exe`; verify its source, license and binary terms separately.
