# Undo the changes made by nsfw_toggle_script.py

import os

main_script = "nsfw_toggle.py"

def main():
    os.system(main_script + " -u")

if __name__ == "__main__":
    main()