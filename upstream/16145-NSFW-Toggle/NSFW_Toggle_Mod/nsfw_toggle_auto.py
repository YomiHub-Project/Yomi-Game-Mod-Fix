# Auto script. Confirm ALL prompts from the main script.

import os

main_script = "nsfw_toggle.py"

def main():
    os.system(main_script + " -y")

if __name__ == "__main__":
    main()