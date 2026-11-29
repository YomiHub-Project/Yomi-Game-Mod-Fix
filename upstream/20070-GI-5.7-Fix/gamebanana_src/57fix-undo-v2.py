import os

# Order matters: we use temporary placeholders to prevent double-replacement issues
undo_map = {
    "ps-t6": "__TEMP_T0__",
    "ps-t0": "__TEMP_T1__",
    "ps-t1": "__TEMP_T2__"
}

restore_map = {
    "__TEMP_T0__": "ps-t0",
    "__TEMP_T1__": "ps-t1",
    "__TEMP_T2__": "ps-t2"
}

def undo_ini_file(filepath):
    filename = os.path.basename(filepath)
    if filename.startswith("DISABLED"):
        print(f"[SKIPPED] {filepath} - Filename starts with 'DISABLED'")
        return

    with open(filepath, 'r', encoding='utf-8') as f:
        lines = f.readlines()

    if not lines or not lines[0].strip() == ";5.7modified":
        print(f"[SKIPPED] {filepath} - Not marked as 5.7modified")
        return

    modified = False
    new_lines = []

    # Remove the modification marker
    lines = lines[1:]

    for line in lines:
        original_line = line
        # First, use temporary placeholders
        for key, temp in undo_map.items():
            if key in line:
                line = line.replace(key, temp)
        # Now restore back to original names
        for temp, original in restore_map.items():
            if temp in line:
                line = line.replace(temp, original)
        if line != original_line:
            modified = True
        new_lines.append(line)

    if modified:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.writelines(new_lines)
        print(f"[UNDONE] {filepath}")
    else:
        print(f"[UNCHANGED] {filepath} - No replacements were needed")

def scan_and_undo_ini_files(root_folder):
    for dirpath, dirnames, filenames in os.walk(root_folder):
        dirnames[:] = [d for d in dirnames if not d.startswith("DISABLED")]

        for filename in filenames:
            if filename.lower().endswith('.ini') and not filename.startswith("DISABLED"):
                full_path = os.path.join(dirpath, filename)
                print(f"[FOUND] {full_path}")
                undo_ini_file(full_path)

if __name__ == "__main__":
    current_dir = os.path.dirname(os.path.abspath(sys.argv[0]))
    print(f"Scanning and undoing changes in .ini files in: {current_dir}")
    scan_and_undo_ini_files(current_dir)
