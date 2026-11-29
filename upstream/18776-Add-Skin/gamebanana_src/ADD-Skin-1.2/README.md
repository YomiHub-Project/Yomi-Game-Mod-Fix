## Greeting Travelers

Welcome to the **Add_Skin Script**, your companion for managing skin mods in Genshin Impact!

---

## How It Works

- Automatically identifies the **namespace `.ini` file** (referred to as `master.ini`) in the same directory.
- Scans all subfolders for additional `.ini` files.
- Dynamically matches paths and namespaces for seamless integration.
- Updates `swapvar` values based on the highest existing number in the `master.ini` file.
- Prompts users for confirmation before integrating new `.ini` files.

> **Note:** The script supports merging individual mods and pre-merged mods (e.g., those merged using the namespace or GIMI toggle script) into the `master.ini` file.
> Learn more about the [GIMI Mod Toggle Script](https://gamebanana.com/tools/11165).

---

## Usage

1. Place the `Add_Skin` script in the folder containing **one namespace `.ini` file** (`master.ini`) and any other mod `.ini` files.
2. Run the script:
   ```bash
   python Add_Skin_<version>.py

   example:-
   python Add_SkinV1.2.py
3. Follow the on-screen prompts to include or skip new .ini files.
4. The script will update the master.ini file with accurate namespace and swapvar values.

>For updates and more details, visit the Add_Skin GitHub Repository([GitHub](https://github.com/CODER-T101/ADD-Skin)).

Thank you for using this tool, and happy gaming!



