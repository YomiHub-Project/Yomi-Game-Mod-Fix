# -*- coding: utf-8 -*-
import urllib.request
import urllib.parse
import json
import os
import re
import sys
import time
import io
from datetime import datetime

if sys.platform == "win32":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding="utf-8", errors="replace")
    sys.stdin  = io.TextIOWrapper(sys.stdin.buffer,  encoding="utf-8", errors="replace")


def c(text, code):
    return "\033[%sm%s\033[0m" % (code, text)

def green(t):  return c(t, "92")
def red(t):    return c(t, "91")
def yellow(t): return c(t, "93")
def blue(t):   return c(t, "94")
def cyan(t):   return c(t, "96")
def bold(t):   return c(t, "1")
def dim(t):    return c(t, "2")
def white(t):  return c(t, "97")


def clear():
    os.system("cls" if sys.platform == "win32" else "clear")


def splash():
    clear()
    print(cyan(r"""
 ________  ________  ___  __    ________   ___  ________  ___  ___  _________  ________      
|\   __  \|\   __  \|\  \|\  \ |\   ___  \|\  \|\   ____\|\  \|\  \|\___   ___\\   ____\     
\ \  \|\  \ \  \|\  \ \  \/  /|\ \  \\ \  \ \  \ \  \___|\ \  \\\  \|___ \  \_\ \  \___|_    
 \ \   __  \ \   _  _\ \   ___  \ \  \\ \  \ \  \ \  \  __\ \   __  \   \ \  \ \ \_____  \   
  \ \  \ \  \ \  \\  \\ \  \\ \  \ \  \\ \  \ \  \ \  \|\  \ \  \ \  \   \ \  \ \|____|\  \  
   \ \__\ \__\ \__\\ _\\ \__\\ \__\ \__\\ \__\ \__\ \_______\ \__\ \__\   \ \__\  ____\_\  \ 
    \|__|\|__|\|__|\|__|\|__| \|__|\|__| \|__|\|__|\|_______|\|__|\|__|    \|__| |\_________\
                                                                                 \|_________|
    """))
    print(bold(yellow("  DOWNLOAD TOOL")))
    print("")
    sys.stdout.flush()
    time.sleep(2.5)
    clear()


HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/124.0.0.0 Safari/537.36"
    ),
    "Accept": "application/json, */*",
    "Accept-Language": "en-US,en;q=0.9",
    "Referer": "https://gamebanana.com/",
}

CONTENT_TYPE_EXT = {
    "application/zip":               ".zip",
    "application/x-zip-compressed":  ".zip",
    "application/x-rar-compressed":  ".rar",
    "application/vnd.rar":           ".rar",
    "application/x-7z-compressed":   ".7z",
    "application/x-tar":             ".tar",
    "application/gzip":              ".gz",
    "application/octet-stream":      "",
}


def api_get(url):
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8", errors="replace"))


def sanitize_name(name):
    name = name.strip()
    name = re.sub(r'[\\/:*?"<>|]', '_', name)
    name = name.rstrip(". ")
    return name[:120] if name else "file"


def ext_from_url(url):
    path = url.split("?")[0].split("#")[0]
    _, ext = os.path.splitext(path)
    return ext.lower() if ext else ".jpg"


def get_filename_from_response(resp, fallback_url):
    cd = resp.headers.get("Content-Disposition", "")
    if cd:
        m = re.search(r'filename\*?=(?:UTF-8\'\')?["\']?([^"\';\r\n]+)', cd, re.IGNORECASE)
        if m:
            name = m.group(1).strip().strip('"\'')
            try:
                name = urllib.parse.unquote(name)
            except Exception:
                pass
            if name:
                return name
    path = fallback_url.split("?")[0].split("#")[0]
    name = path.split("/")[-1]
    return name if name else "file"


def extract_mod_id_and_type(page_url):
    m = re.search(r'gamebanana\.com/([a-z]+)/(\d+)', page_url)
    if m:
        section = m.group(1).rstrip("s").capitalize()
        return section, m.group(2)
    return "Mod", None


def build_image_url(img_obj):
    base = img_obj.get("_sBaseUrl", "").rstrip("/")
    fname = (img_obj.get("_sFile") or img_obj.get("_sFile220") or img_obj.get("_sFile100"))
    if base and fname:
        return base + "/" + fname
    return img_obj.get("_sUrl", "")


def format_size(size_b):
    if size_b >= 1024 * 1024:
        return "%.1f MB" % (size_b / 1024 / 1024)
    elif size_b > 0:
        return "%d KB" % (size_b // 1024)
    return "? KB"


from datetime import datetime, UTC

def format_ts(ts):
    try:
        return datetime.fromtimestamp(
            int(ts),
            UTC
        ).strftime("%Y-%m-%d")
    except Exception:
        return "unknown"


def download_file_with_bar(url, folder_path, forced_name=""):
    if not url:
        return False
    if url.startswith("//"):
        url = "https:" + url
    try:
        req = urllib.request.Request(url, headers=HEADERS)
        with urllib.request.urlopen(req, timeout=120) as resp:
            ct = resp.headers.get("Content-Type", "").split(";")[0].strip().lower()
            cd_name = get_filename_from_response(resp, url)

            if forced_name:
                fname = forced_name
                if not os.path.splitext(fname)[1]:
                    ext = CONTENT_TYPE_EXT.get(ct, "")
                    if not ext and ct:
                        sub = ct.split("/")[-1].lstrip("x-")
                        ext = "." + sub if sub and len(sub) <= 5 else ""
                    fname += ext
            elif cd_name and os.path.splitext(cd_name)[1]:
                fname = cd_name
            else:
                fname = url.split("?")[0].split("#")[0].split("/")[-1] or "mod_file"
                if not os.path.splitext(fname)[1]:
                    fname += CONTENT_TYPE_EXT.get(ct, "")

            full_path = os.path.join(folder_path, sanitize_name(fname))
            total_size = int(resp.headers.get("Content-Length", 0))
            downloaded = 0
            chunk_size = 65536

            with open(full_path, "wb") as f:
                while True:
                    chunk = resp.read(chunk_size)
                    if not chunk:
                        break
                    f.write(chunk)
                    downloaded += len(chunk)
                    if total_size > 0:
                        pct = int(downloaded * 100 / total_size)
                        filled = int(downloaded * 40 / total_size)
                        bar = green("[" + "#" * filled + dim("-" * (40 - filled)) + green("]"))
                        dl_kb = downloaded // 1024
                        tot_kb = total_size // 1024
                        print("\r  %s  %d/%d KB  %d%%" % (bar, dl_kb, tot_kb, pct),
                              end="", flush=True)

            if total_size > 0:
                print()

        size_kb = os.path.getsize(full_path) // 1024
        print("  %s  %s  %s" % (
            green("[OK]"),
            white(os.path.basename(full_path)),
            dim("(%d KB)" % size_kb)
        ))
        return True

    except Exception as e:
        print("\n  %s  %s" % (red("[FAIL]"), str(e)))
        return False


def parse_selector(raw, total):
    raw = raw.strip().lower()

    if total <= 0:
        return set()

    if not raw:
        return set(range(1, min(total, 3) + 1))

    if raw in ("a", "all"):
        return set(range(1, total + 1))

    indices = set()

    for part in raw.split(","):
        part = part.strip()

        if "-" in part:
            try:
                a, b = map(int, part.split("-", 1))
                if a > b:
                    a, b = b, a
                indices.update(range(a, b + 1))
            except ValueError:
                pass
        else:
            try:
                indices.add(int(part))
            except ValueError:
                pass

    return {i for i in indices if 1 <= i <= total}


def divider():
    print(dim("  " + "-" * 50))


def print_header():
    print(bold(cyan("  ===  Arknights Mod Downloader  ===")))
    print(dim("  Paste URL. Add  f / fast / !  after URL for instant full download."))


def ask_url():
    print("")
    raw = input(bold("  URL > ")).strip()
    if not raw:
        return None, False
    parts = raw.split()
    url = parts[0]
    fast = len(parts) > 1 and parts[1].lower() in ("f", "fast", "!")
    if not url.startswith("http"):
        url = "https://" + url
    return url, fast


def ask_again():
    print("")
    raw = input(bold("  One more? [y / + / n / -] > ")).strip().lower()
    return raw in ("y", "yes", "+", "н")


def process_one(page_url, fast=False, base_dir=None):
    item_type, mod_id = extract_mod_id_and_type(page_url)

    if not mod_id:
        print(red("  [ERROR] Cannot extract mod ID from URL."))
        return

    print("")
    print(dim("  Searching..."))

    profile_url = "https://gamebanana.com/apiv11/%s/%s/ProfilePage" % (
        item_type,
        mod_id
    )

    try:
        data = api_get(profile_url)
    except Exception as e:
        print(red("  [ERROR] API request failed: %s" % e))
        return

    if not isinstance(data, dict):
        print(red("  [ERROR] Unexpected API response."))
        return

    title = data.get("_sName", "").strip()
    author = (data.get("_aSubmitter") or {}).get("_sName", "unknown")
    game = (data.get("_aGame") or {}).get("_sName", "unknown")
    cat_root = (data.get("_aRootCategory") or {}).get("_sName", "")
    cat_sub = (data.get("_aSubCategory") or {}).get("_sName", "")
    ts_added = data.get("_tsDateAdded", 0)
    date_str = format_ts(ts_added)

    files_raw = data.get("_aFiles", [])

    if isinstance(files_raw, dict):
        files = list(files_raw.values())
    elif isinstance(files_raw, list):
        files = files_raw
    else:
        files = []

    preview = data.get("_aPreviewMedia", {})

    all_screenshots = []

    if isinstance(preview, dict):

        for img in preview.get("_aImages", []):

            url = build_image_url(img)
            caption = img.get("_sCaption", "")

            if url:
                all_screenshots.append((url, caption, 0))

    elif isinstance(preview, list):

        for img in preview:

            if not isinstance(img, dict):
                continue

            url = build_image_url(img)
            caption = img.get("_sCaption", "")

            if url:
                all_screenshots.append((url, caption, 0))

    if not files and not all_screenshots:
        print(red("  [ERROR] No files or screenshots found."))
        return

    found = green("FOUND")

    print("")
    divider()

    print("  %s" % found)
    print("  %s  %s" % (dim("URL:"), white(page_url)))
    print("  %s  %s" % (
        dim("Name:"),
        bold(white(title or "(no title)"))
    ))
    print("  %s  %s" % (dim("Author:"), yellow(author)))
    print("  %s  %s" % (dim("Game:"), cyan(game)))

    if cat_root:
        print("  %s  %s" % (dim("Category:"), white(cat_root)))

    if cat_sub:
        print("  %s  %s" % (dim("Sub-category:"), white(cat_sub)))

    print("  %s  %s" % (dim("Date added:"), white(date_str)))

    total_size = sum(
        f.get("_nFilesize", 0)
        for f in files
        if isinstance(f, dict)
    )

    if total_size:
        print("  %s  %s" % (
            dim("Files size:"),
            white(format_size(total_size))
        ))

    divider()

    # ==========================================================
    # FAST MODE
    # ==========================================================

    if fast:

        print(dim(
            "  Fast mode: downloading ALL screenshots and ALL files."
        ))

        ss_to_download = [
            (i + 1, url, cap)
            for i, (url, cap, _) in enumerate(all_screenshots)
        ]

        chosen_files = files

    # ==========================================================
    # NORMAL MODE
    # ==========================================================

    else:

        # ----------------------------
        # SCREENSHOTS
        # ----------------------------

        if len(all_screenshots) == 0:

            ss_to_download = []

        elif len(all_screenshots) == 1:

            print("")
            print(dim("  One screenshot found. Auto-selected."))

            url, cap, _ = all_screenshots[0]

            ss_to_download = [
                (1, url, cap)
            ]

        else:

            print("")
            print(cyan(
                "  Found %d screenshots. Select:"
                % len(all_screenshots)
            ))

            print(
                dim(
                    "  one[1]  several[1,2,3]  "
                    "range[1-3]  all[a]  blank = first 3"
                )
            )

            for i, (url, cap, _) in enumerate(all_screenshots, 1):

                label = cap if cap else ("screenshot_%02d" % i)

                print(
                    "  %s  %s"
                    % (
                        yellow("[%d]" % i),
                        dim(label)
                    )
                )

            print("")

            raw_ss = input(
                bold("  Screenshots > ")
            ).strip()

            ss_sel = parse_selector(
                raw_ss,
                len(all_screenshots)
            )

            ss_to_download = []

            for idx in sorted(ss_sel):

                url, cap, _ = all_screenshots[idx - 1]

                ss_to_download.append(
                    (idx, url, cap)
                )

        # ----------------------------
        # FILES
        # ----------------------------

        if len(files) == 0:

            chosen_files = []

        elif len(files) == 1:

            print("")
            print(dim("  One file found. Auto-selected."))

            chosen_files = files

        else:

            print("")
            print(cyan(
                "  Found %d file(s). Select:"
                % len(files)
            ))

            print(
                dim(
                    "  one[1]  several[1,2,3]  "
                    "range[1-3]  all[a]"
                )
            )

            for i, f in enumerate(files, 1):

                fname = f.get("_sFile") or "(unknown)"
                size_b = f.get("_nFilesize", 0)
                desc = f.get("_sDescription") or ""

                line = "  %s  %s  %s" % (
                    yellow("[%d]" % i),
                    blue(fname),
                    dim("(" + format_size(size_b) + ")")
                )

                if desc:
                    line += "  " + dim("- " + desc)

                print(line)

            print("")

            raw_f = input(
                bold("  Files > ")
            ).strip().lower()

            if not raw_f or raw_f in ("a", "all"):

                chosen_files = files

            else:

                indices = set()

                for part in raw_f.split(","):

                    part = part.strip()

                    if "-" in part:

                        try:
                            a, b = map(
                                int,
                                part.split("-", 1)
                            )

                            if a > b:
                                a, b = b, a

                            indices.update(
                                range(a, b + 1)
                            )

                        except ValueError:
                            pass

                    else:

                        try:
                            indices.add(int(part))
                        except ValueError:
                            pass

                chosen_files = [
                    files[i - 1]
                    for i in sorted(indices)
                    if 1 <= i <= len(files)
                ]

                if not chosen_files:
                    chosen_files = files

    folder_name = (
        sanitize_name(title)
        if title
        else ("mod_" + mod_id)
    )

    root = (
        base_dir
        or os.path.dirname(
            os.path.abspath(__file__)
        )
    )

    folder_path = os.path.join(
        root,
        folder_name
    )

    os.makedirs(
        folder_path,
        exist_ok=True
    )

    print("")
    divider()
    print(dim("  Downloading..."))
    divider()

    # ==========================================================
    # FILE DOWNLOADS
    # ==========================================================

    for n, file_info in enumerate(chosen_files, 1):

        if not isinstance(file_info, dict):
            continue

        dl_url = (
            file_info.get("_sDownloadUrl")
            or file_info.get("_sUrl")
            or ""
        )

        fname = (
            file_info.get("_sFile")
            or "mod_file"
        )

        size_b = file_info.get(
            "_nFilesize",
            0
        )

        if not dl_url:

            print(
                yellow(
                    "  [SKIP] no URL: %s"
                    % fname
                )
            )

            continue

        print("")
        print(
            "  %s [file]  %s  %s"
            % (
                yellow("[%d]" % n),
                white(fname),
                dim("(" + format_size(size_b) + ")")
            )
        )

        download_file_with_bar(
            dl_url,
            folder_path,
            forced_name=fname
        )

    # ==========================================================
    # SCREENSHOT DOWNLOADS
    # ==========================================================

    for idx, img_url, caption in ss_to_download:

        if img_url.startswith("//"):
            img_url = "https:" + img_url

        elif img_url.startswith("/"):
            img_url = (
                "https://gamebanana.com"
                + img_url
            )

        ext = ext_from_url(img_url)

        if not ext:
            ext = ".jpg"

        if idx == 1:

            screenshot_name = "preview" + ext
            label = "preview"

        else:

            screenshot_name = (
                "screenshot %d%s"
                % (idx, ext)
            )

            label = (
                "screenshot %d"
                % idx
            )

        dest = os.path.join(
            folder_path,
            screenshot_name
        )

        print("")
        print(
            "  %s [screenshot]  %s"
            % (
                yellow("[%d]" % idx),
                white(label)
            )
        )

        try:

            req = urllib.request.Request(
                img_url,
                headers=HEADERS
            )

            with urllib.request.urlopen(
                req,
                timeout=60
            ) as resp:

                img_data = resp.read()

            with open(dest, "wb") as f:
                f.write(img_data)

            print(
                "  %s  %s"
                % (
                    green("[OK]"),
                    dim(
                        "(%d KB)"
                        % (
                            len(img_data)
                            // 1024
                        )
                    )
                )
            )

        except Exception as e:

            print(
                "  %s  %s"
                % (
                    red("[FAIL]"),
                    str(e)
                )
            )

        time.sleep(0.1)

    link_file = os.path.join(
        folder_path,
        "source_url.txt"
    )

    with open(
        link_file,
        "w",
        encoding="utf-8"
    ) as f:

        f.write(
            "Source : %s\n"
            % page_url
        )

        if title:
            f.write(
                "Name   : %s\n"
                % title
            )

    print("")
    divider()

    print(
        green(
            "  Done!  Saved to: %s"
            % folder_path
        )
    )

    divider()


def main():
    if sys.platform == "win32":
        os.system("chcp 65001 >nul 2>&1")
        os.system("")

    splash()
    print_header()

    while True:
        url, fast = ask_url()

        if not url:
            print(red("  No URL entered. Exiting."))
            break

        process_one(url, fast=fast)

        if not ask_again():
            print("")
            print(bold(cyan("  Bye!")))
            break

        clear()
        print_header()


if __name__ == "__main__":
    main()
