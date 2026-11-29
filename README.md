# Yomi-Game-Mod-Fix

Bộ công cụ **sửa mod 3Dmigoto** (Genshin Impact / GIMI…) và **công cụ skin GTA V**, viết lại bằng C++ thuần (Win32, Windows 7+), dùng trực tiếp trong **[Yomi-Game Mod Launcher](https://github.com/YomiHub-Project/Yomi-Game-Mode)** từ bản **[0.0.5.1](https://github.com/YomiHub-Project/Yomi-Game-Mode/releases/tag/v0.0.5.1)** (0.0.6 thêm 6 công cụ) (*trang game → Công cụ sửa mod*).

Thay cho các công cụ Python/Qt/.NET riêng lẻ, mỗi bản 8–50 MB, toàn bộ phần sửa mod ở đây gói gọn trong một tệp [`src/gbtools.cpp`](src/gbtools.cpp) (~40 KB mã nguồn), không cần Python, không dùng regex. Tệp này chỉ sửa đúng các dòng cần sửa, mọi byte còn lại giữ nguyên.

## Công cụ được tích hợp

Chủ dự án xác nhận ngày 29/11/2026 rằng các tác giả đã đồng ý cho sửa đổi và tích hợp. Bản quyền vẫn thuộc tác giả gốc. Mã nguồn gốc và thông tin chi tiết nằm trong [`upstream/`](upstream/).

| GameBanana | Công cụ | Tác giả | Trong Yomi |
|---|---|---|---|
| [25017](https://gamebanana.com/tools/25017) | ORFix Repair (sửa da xanh/vàng, phản chiếu, viền, trang điểm mặt) | Flying Edelweiss | `ModFixKind::ORFix`, `FaceFix` |
| [21138](https://gamebanana.com/tools/21138) | ORFix Applier for Complex Toggle Mods | Sanddino | `ListFixSections` + `ModFixKind::ORFixComplex` |
| [21052](https://gamebanana.com/tools/21052) | Face Fix Updated | Sanddino | `ModFixKind::FaceFix` |
| [20070](https://gamebanana.com/tools/20070) | GI 3DMigoto Fix (5.7) + Undo | ZaRe4p3r | `ModFixKind::Slot57` / `Slot57Undo` |
| [18776](https://gamebanana.com/tools/18776) | Add_Skin Script | beast_w11 (CODER-T101) | `MergeSkinsIntoMaster` |
| [17415](https://gamebanana.com/tools/17415) | In-Game Mod Manager / Global Merger for GIMI | Nurarihyon | cài vào importer (Cài đặt → Công cụ cộng đồng) |
| [24597](https://gamebanana.com/tools/24597) | ARG Mod Manager | arccotx | tính năng quản lý mod + tải bản gốc |
| [22534](https://gamebanana.com/tools/22534) | Mod Manager Pro | CaffeineMod | tính năng quản lý mod + tải bản gốc |
| [20486](https://gamebanana.com/tools/20486) | FlairX Mod Manager | Jank8 | tải bản gốc |
| [20342](https://gamebanana.com/tools/20342) | EMMM | reynal.ivan | "Chỉ bật mod này", chọn nhiều + tải bản gốc |
| [14912](https://gamebanana.com/tools/14912) | 4.1 Fix All Character Mods (V2.6) — **0.0.6** | SilentNightSound (+ LeoMods) | `ModFixKind::Gi41` (bảng `src/gi41_table.inc`) |
| [15928](https://gamebanana.com/tools/15928) | Toggle merge mod with correct transparency — **0.0.6** | golanah921 | `MergeSkinsIntoMaster2` (giữ độ trong suốt từng skin) |
| [16145](https://gamebanana.com/tools/16145) | NSFW ON/OFF Toggle for Merged Skins — **0.0.6** | Freyzer | `ApplyNsfwToggle` + `Mods\nsfw_toggle.ini` |
| [15208](https://gamebanana.com/tools/15208) | 3DMigoto GIMI Launcher+ — **0.0.6** | KawaiiBiscuit | Yomi: ứng dụng chạy kèm game (`hmm.cpp`) |
| [16627](https://gamebanana.com/tools/16627) | QuickModStarter — **0.0.6** | reynal.ivan | Yomi: Khởi chạy + Mod, bỏ qua app đang chạy |
| [19615](https://gamebanana.com/tools/19615) | Run 3dmigoto and Genshin in one click (GPL v3) — **0.0.6** | usio0 | Yomi: lối tắt không UAC (Task Scheduler) |
| LeoTools | ORFix.ini 0.9.21 (MPL-2.0) | leotorrez & AGMG | [`tools/ORFix/`](tools/ORFix/) — `EnsureORFixLibrary` |
| gta5-mods | AddedPeds Generator & Importer for Simple Trainer | DeathOverload | `GenerateAddedPeds`, `ImportAddedPeds` |

Bốn trình quản lý mod đầy đủ (ARG, Mod Manager Pro, FlairX, EMMM) là ứng dụng riêng nặng 14–136 MB và không công bố mã nguồn (trừ FlairX). Vì vậy chúng không được nhúng vào app: các tính năng hay được làm lại trong Yomi, còn bản gốc được tải theo yêu cầu từ GameBanana.

## Cách hoạt động

- **Luôn xem trước**: `RunModFix(..., preview=true)` trả về danh sách thay đổi (tệp, dòng, quy tắc, trước → sau) mà không ghi gì.
- **Sao lưu theo lô**: trước khi ghi, mọi tệp bị sửa được chép vào `<mod>\_yomi_fix_backup\<thời gian>\`. `RollbackModFix` khôi phục lô mới nhất, khôi phục nhiều lần liên tiếp thì quay lui từng bước.
- **An toàn trước hết (SAFE-001)**:
  - Chỉ sửa khi bố cục texture được nhận ra (2/3/4 slot, cùng gốc tên, tệp texture tồn tại).
  - Bỏ qua thư viện dùng chung (`namespace = global\…`, TexFx, GIMI), section trùng tên, tệp UTF-16 và tệp `DISABLED`.
  - Từ chối chạy trên cả thư mục `Mods`, chỉ chạy trên một mod.
- **ORFix/NNFix**: chèn `run = CommandList\global\ORFix\ORFix` (bố cục NormalMap/Diffuse/LightMap) hoặc `…\NNFix` (Diffuse/LightMap, Diffuse/LightMap/MetalMap/ShadowRamp) ngay sau nhóm `ps-t`. Mỗi nhánh `if/else` được xử lý riêng; mod đã có fix thì bỏ qua (chạy lại nhiều lần vẫn cho cùng kết quả).
- **Face Fix**: trong section mặt, `ps-t0 = ResourceX` → `this = ResourceX`.
- **Sửa 5.7**: `ps-t0/1/2` → `ps-t6/0/1`, kèm dòng đánh dấu `; YomiFix57` để hoàn tác chính xác.
- **Gộp skin**: mỗi skin con được đổi tên section (`_YS<n>`), đổi tên biến (`$x_ys<n>`) và thêm tiền tố thư mục vào đường dẫn texture. Phần thân của `TextureOverride` được bọc trong `if $swapvar == n`; master có `[KeySwap]` để đổi skin; `.ini` con được đổi tên thành `DISABLED_…`.
- **4.1 Fix (0.0.6)**: nếu `.ini` chứa hash draw VB cũ (hoặc hash position) của nhân vật có trong bảng, thêm `[TextureOverride41FixVertexLimitRaise<n>] hash = <mới>`; đã có hash mới thì bỏ qua.
- **NSFW ON/OFF (0.0.6)**: nhân đôi `[KeySwap]` thành khối OFF (`$\NSFWtoggle\nsfw == 0`, chỉ skin an toàn) và ON (tất cả skin), thêm reset trong `[Present]` khi đang ở skin NSFW mà tắt NSFW.
- **GTA V AddedPeds**: CSV → `[AddedPeds]` (cho ra kết quả giống hệt `.bat` gốc), rồi thay mục `[AddedPeds]` trong `trainerv.ini` (có sao lưu `.yomi.bak`). Chỉ là danh sách ped/skin.

## Kiểm thử

```sh
# Linux: kiểm tra logic bằng Win32 giả lập (14 mục)
clang++ -std=c++17 -Itests -Isrc tests/linux_harness.cpp src/gbtools.cpp -o t && ./t   # tests/windows.h = Win32 giả lập
```

Trong ứng dụng, `YomiGameModLauncher.exe --selftest` gọi `SelftestGbTools()` — bản 0.0.5.1: 74/74 mục trên x64 và x86 (12 mục công cụ sửa mod + 2 mục AddedPeds).

## Không tích hợp

Thư mục dự án "Game - Grand Theft Auto V" còn có trainer gian lận GTA V "+23", bản vá xdelta "remove all http" cho exe GTA VI PC và xdeltaUI đã chỉnh sửa. Các tệp này **không được đưa vào**: Yomi chỉ hỗ trợ mod hình ảnh/skin, không có cheat, không sửa exe game, không vượt kiểm tra bản quyền.

## Giấy phép

Mã của Yomi (`src/`, `tests/`, `docs/`): **GPL-3.0** ([LICENSE](LICENSE)). `tools/ORFix/`: MPL-2.0. `upstream/<công cụ>/`: giấy phép của tác giả gốc (xem `INFO.md`).
