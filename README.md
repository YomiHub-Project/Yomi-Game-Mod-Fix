<p align="center">
  <a href="https://github.com/YomiHub-Project/Yomi-Game-Mode"><img width=120px height=120px src="https://raw.githubusercontent.com/YomiHub-Project/Yomi-Logo/main/Yomi-Game%20Mode.png" alt="Yomi-Game Mod Launcher"></a>
</p>

<h3 align="center">Yomi-Game-Mod-Fix</h3>

<div align="center">

[![Status](https://img.shields.io/badge/status-active-success.svg)]()
[![Launcher](https://img.shields.io/badge/launcher-%E2%89%A5%200.0.5.1-orange.svg)](https://github.com/YomiHub-Project/Yomi-Game-Mode/releases)
[![License](https://img.shields.io/badge/license-GPL--3.0-blue.svg)](LICENSE)

</div>

---

<p align="center"> Công cụ sửa mod 3Dmigoto và công cụ skin GTA V cho Yomi-Game Mod Launcher (C++ thuần, Windows 7+).
    <br> 3Dmigoto mod fix tools and GTA V skin tools for Yomi-Game Mod Launcher (plain C++, Windows 7+).
</p>

## 📝 Mục lục / Table of Contents
- [Giới thiệu / About](#about)
- [Bắt đầu / Getting Started](#getting_started)
- [Kiểm thử / Running the tests](#tests)
- [Sử dụng / Usage](#usage)
- [Phát hành / Deployment](#deployment)
- [Xây dựng bằng / Built Using](#built_using)
- [Đóng góp / Contributing](#contributing)
- [Tác giả / Authors](#authors)
- [Ghi nhận / Acknowledgements](#acknowledgement)

## 🧐 Giới thiệu / About <a name = "about"></a>
Bộ công cụ **sửa mod 3Dmigoto** (Genshin Impact / GIMI…) và **công cụ skin GTA V**, viết lại bằng C++ thuần (Win32, Windows 7+), dùng trực tiếp trong **[Yomi-Game Mod Launcher](https://github.com/YomiHub-Project/Yomi-Game-Mode)** từ bản **[0.0.5.1](https://github.com/YomiHub-Project/Yomi-Game-Mode/releases/tag/v0.0.5.1)** (0.0.6 thêm 6 công cụ, **0.0.7** thêm GB 16433 và GB 23016) (*trang game → Công cụ sửa mod*).

Thay cho các công cụ Python/Qt/.NET riêng lẻ, mỗi bản 8–50 MB, toàn bộ phần sửa mod ở đây gói gọn trong một tệp [`src/gbtools.cpp`](src/gbtools.cpp) (~40 KB mã nguồn), không cần Python, không dùng regex. Tệp này chỉ sửa đúng các dòng cần sửa, mọi byte còn lại giữ nguyên.

### Phân loại theo game / Tools per game
| Game | Công cụ dùng được |
|---|---|
| Genshin Impact | **Công cụ gốc 0.0.9: GamingFix 4.8, 4.1 Fix V2.6, 7.2 Fix (.exe)**, 25017 ORFix Repair, 21138 ORFix nhiều toggle, 21052 Face Fix, 20070 sửa 5.7 / hoàn tác, 14912 sửa 4.1, **16433 sửa 7.2**, 18776 gộp skin, 15928 gộp giữ trong suốt, 16145 NSFW ON/OFF, 17415 In-Game Mod Manager, 15208/16627/19615 khởi chạy, LeoTools ORFix.ini |
| Honkai: Star Rail | HSR 2.0 Fix (Petrascyll, Python — chạy thủ công), các công cụ của dòng dưới |
| Honkai Impact 3rd, Honkai: Star Rail, Zenless Zone Zero | ORFix/NNFix (25017) + ORFix.ini, gộp skin (18776/15928), quản lý mod (24597, 22534, 20342), khởi chạy kèm (15208/16627) |
| Wuthering Waves, Arknights: Endfield, Tower of Fantasy | gộp skin (18776/15928), quản lý mod; Endfield: **23016** cách lưu mod tải về |
| Blue Archive, Punishing: Gray Raven, Aether Gazer, The Seven Deadly Sins | (mod asset — không dùng công cụ sửa .ini) cách lưu mod tải về (23016) |
| Grand Theft Auto V | AddedPeds Generator & Importer (gta5-mods, DeathOverload) |
| Mọi game | **23016**: `preview` + `source_url.txt` khi tải mod trong app |

## 🏁 Bắt đầu / Getting Started <a name = "getting_started"></a>
### Cấu trúc / Layout
```
src/gbtools.cpp        toàn bộ công cụ sửa mod (C++17, Win32)
src/gi41_table.inc     bảng hash 4.1 (GB 14912)     src/gi72_table.inc  bảng 7.2 (GB 16433)
tools/ORFix/           ORFix.ini (LeoTools, MPL-2.0)
tools/genshin-impact/  GamingFix (mã nguồn)        tools/honkai-star-rail/  HSR 2.0 Fix (Python)
tools.json             danh mục "Công cụ gốc" cho launcher 0.0.9 (tệp .exe trên GitHub Releases)
upstream/<id-tên>/     bản gốc + INFO.md (tác giả, giấy phép, xác nhận cho phép)
tests/                 harness Linux (Win32 giả lập)
```
### Cách hoạt động / How it works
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
- **7.2 Fix (0.0.7, GB 16433)**: theo thứ tự 4.1 → ánh xạ lại vertex group các tệp `*blend*.buf` cạnh `.ini` khi gặp hash kích hoạt (bản ghi 32 byte: 4 trọng số float + 4 chỉ số uint32, chỉ đổi chỉ số có trọng số ≠ 0) → 4.3 → 4.4–4.7 → 5.4 → 7.2; trong mỗi nhóm, cặp `cũ == mới` đã có trong tệp nghĩa là "đã cập nhật" và dừng nhóm đó.
- **4.1 Fix (0.0.6)**: nếu `.ini` chứa hash draw VB cũ (hoặc hash position) của nhân vật có trong bảng, thêm `[TextureOverride41FixVertexLimitRaise<n>] hash = <mới>`; đã có hash mới thì bỏ qua.
- **NSFW ON/OFF (0.0.6)**: nhân đôi `[KeySwap]` thành khối OFF (`$\NSFWtoggle\nsfw == 0`, chỉ skin an toàn) và ON (tất cả skin), thêm reset trong `[Present]` khi đang ở skin NSFW mà tắt NSFW.
- **GTA V AddedPeds**: CSV → `[AddedPeds]` (cho ra kết quả giống hệt `.bat` gốc), rồi thay mục `[AddedPeds]` trong `trainerv.ini` (có sao lưu `.yomi.bak`). Chỉ là danh sách ped/skin.

## 🔧 Kiểm thử / Running the tests <a name = "tests"></a>
```sh
# Linux: kiểm tra logic bằng Win32 giả lập (14 mục)
clang++ -std=c++17 -Itests -Isrc tests/linux_harness.cpp src/gbtools.cpp -o t && ./t   # tests/windows.h = Win32 giả lập
```

Trong ứng dụng, `YomiGameModLauncher.exe --selftest` gọi `SelftestGbTools()` — bản 0.0.5.1: 74/74 mục trên x64 và x86 (12 mục công cụ sửa mod + 2 mục AddedPeds).

## 🎈 Sử dụng / Usage <a name="usage"></a>
Trong launcher: trang game → **Công cụ sửa mod** (xem trước → áp dụng → hoàn tác), **Sửa skin sau cập nhật game**, **Dọn & kiểm tra mod**, GTA V → **Danh sách skin cho Simple Trainer**.

## 🚀 Phát hành / Deployment <a name = "deployment"></a>
`src/` được biên dịch thẳng vào `YomiGameModLauncher.exe` (repo Yomi-Game-Mode); thay đổi ở đây được đồng bộ vào bản phát hành tiếp theo.

**Công cụ gốc (0.0.9):** các tệp `.exe` của tác giả gốc không nằm trong git mà ở **[Releases](https://github.com/YomiHub-Project/Yomi-Game-Mod-Fix/releases)** (bản hiện tại: [`external-tools-2026.12.02`](https://github.com/YomiHub-Project/Yomi-Game-Mod-Fix/releases/tag/external-tools-2026.12.02), có `SHA256SUMS.txt`). [`tools.json`](tools.json) liệt kê tệp, SHA-256 và cách chạy; launcher tải, kiểm tra hash, sao lưu thư mục mod rồi chạy công cụ trong thư mục đó. Chi tiết và cách thêm công cụ: [`tools/README.md`](tools/README.md).

## ⛏️ Xây dựng bằng / Built Using <a name = "built_using"></a>
- C++17, Win32 API (MSVC 2022 /MT, MinGW-w64) — không Python, không regex, không .NET.

## ✍️ Đóng góp / Contributing <a name = "contributing"></a>
Báo lỗi/đề xuất tại [Issues của Yomi-Game-Mode](https://github.com/YomiHub-Project/Yomi-Game-Mode/issues). Công cụ mới phải có giấy phép hoặc sự cho phép của tác giả.

## ✍️ Tác giả / Authors <a name = "authors"></a>
- [YomiHub-Project](https://github.com/YomiHub-Project) — Publisher: **Yomi-Project** (bản viết lại C++).
- Tác giả các công cụ gốc (GameBanana / GitHub / gta5-mods) / Original tool authors:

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
| [16433](https://gamebanana.com/tools/16433) | 7.2 Fix All Character Mods! — **0.0.7** | Gustav0, LeoTorreZ, SilentNightSound | `ModFixKind::Gi72` (bảng `src/gi72_table.inc`, ánh xạ lại VG `*blend*.buf`) |
| [23016](https://gamebanana.com/tools/23016) | Arknights download tool — **0.0.7** | zzninj4 | Yomi: `SaveModPageExtras` (preview + `source_url.txt` cho mọi mod tải về) |
| LeoTools | ORFix.ini 0.9.21 (MPL-2.0) | leotorrez & AGMG | [`tools/ORFix/`](tools/ORFix/) — `EnsureORFixLibrary` |
| GameBanana (AGMG) | GamingFix 4.8 — **0.0.9** | Gustav0 | Công cụ gốc `gi-gamingfix` ([`tools/genshin-impact/gamingfix/`](tools/genshin-impact/gamingfix/)) |
| GameBanana | HSR 2.0 Fix (V2-a) — **0.0.9** | Petrascyll | mã nguồn [`tools/honkai-star-rail/hsr-fix-2.0/`](tools/honkai-star-rail/hsr-fix-2.0/) |
| gta5-mods | AddedPeds Generator & Importer for Simple Trainer | DeathOverload | `GenerateAddedPeds`, `ImportAddedPeds` |

Bốn trình quản lý mod đầy đủ (ARG, Mod Manager Pro, FlairX, EMMM) là ứng dụng riêng nặng 14–136 MB và không công bố mã nguồn (trừ FlairX). Vì vậy chúng không được nhúng vào app: các tính năng hay được làm lại trong Yomi, còn bản gốc được tải theo yêu cầu từ GameBanana.

Danh sách đầy đủ các dự án GitHub và phần mềm liên quan: **[CREDITS.md](CREDITS.md)**.

## 🎉 Ghi nhận / Acknowledgements <a name = "acknowledgement"></a>
- leotorrez/LeoTools (ORFix.ini), SilentNightSound/GI-Model-Importer, SpectrumQT/XXMI-Launcher, SilvVF/HoyoModManagerGo.
- **Không tích hợp / Not integrated:** Thư mục dự án "Game - Grand Theft Auto V" còn có trainer gian lận GTA V "+23", bản vá xdelta "remove all http" cho exe GTA VI PC và xdeltaUI đã chỉnh sửa. Các tệp này **không được đưa vào**: Yomi chỉ hỗ trợ mod hình ảnh/skin, không có cheat, không sửa exe game, không vượt kiểm tra bản quyền.
- Tên, logo và nhãn hiệu game thuộc về chủ sở hữu tương ứng; dự án không liên kết với nhà phát hành.

## Giấy phép / License
Mã của Yomi (`src/`, `tests/`, `docs/`): **GPL-3.0** ([LICENSE](LICENSE)). `tools/ORFix/`: MPL-2.0. `tools/genshin-impact/`, `tools/honkai-star-rail/` và tệp trên Releases: bản quyền của tác giả gốc (xem `INFO.md`). `upstream/<công cụ>/`: giấy phép của tác giả gốc (xem `INFO.md`).
