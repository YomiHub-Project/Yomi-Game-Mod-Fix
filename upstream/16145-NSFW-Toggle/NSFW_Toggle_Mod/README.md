# GIMI NSFW In-game Toggle Script for Merged Skins

## Requirements

Run **install_dependencies.bat** to get the python libraries needed.

## Instructions

- Copy the **nsfw_toggle.ini** to the Mods root folder (3dmigoto/Mods/nsfw_toggle.ini)

- Copy the script **nsfw_toggle.py** into a character skins folder

- Tag NSFW skin folders, which you want to skip when NSFW is OFF, with 'NSFW'

> ### Example Folders
>
> - Shogun - Armor
> - Shogun - Cyberpunk
> - Shogun - Bikini NSFW
> - Shogun - Skimpy Attire NSFW

- Execute script and follow prompts in console

- If all went good reload mods with F10 and press N to toggle NSFW ON/OFF

- Try cycling skins and test that NSFW tagged are being skipped when NSFW is OFF.

## Configuration

You can change some parameters in the NSFW_Toggle_config.json file

- Include vanilla skin or not (default: false).
  This is an assumption, it will not add vanilla skin, it depends on the merge script you used for merging then previously.
- Namespace and variable names if you have some name collision

## Automated Process

Okay so you want to do it on 1 click.
You can run some auxiliar scripts from "NSFW Toggle All in 1 click script" folder.

Be careful!! Use it ONLY in a folder where **ONLY have character folders**. Don't really know if you could break any other mod that's not a character, but be careful. Anyway you can delete the new .ini and undo to backup (renaming the backup .ini name to original)

- **NSFW Toggle All Automated**: Run NSFW Toggle Script in ALL folders Automatically (ALL values will be default)
- **NSFW Toggle All Customized**: The same but now you will see each iteration if you need to input something or see if something went wrong.
- **Insert All Scripts into Folders**: Copy the Scripts to each Character Folder so you can run individually on needed. Useful when you change one character skin and don't need to run it on ALL the rest of the characters.

## Paimon Icon ON/OFF

I made a custom Paimon Icon over the map that depends on NSFW Toggle ON/OFF state, so you can know if it's ON by the Paimon with blush.

If you don't like it simply delete it.

---

Enjoy! ✨

Remember to press N to be SAFE for work 😉
