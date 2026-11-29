# Author: Freyzer

# Add NSFW ON/OFF Toggle as a filter to any Variant/Skin you have merged previously in a 'merged.ini' or any .ini in this folder.
# It reads your folders order and assumes the merged.ini cycle is the same as the folders order.
# So be sure to merge your skins/variants in the same order as folders (alphabetical), which may be by default

# I RECOMMEND to use the Toggle Using Namespaces Script to merge skins before (https://gamebanana.com/tools/15681)
# Or any other merging script that have a default cycle order with vanilla as the FIRST skin, like this:

#   0: Vanilla
#   1: Skin 1
#   2: Skin 2
#   ...

# Or you can disable Vanilla if it's not merged, editing the config file (NSFW_Toggle_config.json) or using the -v flag

# You also need to copy the nsfw_toggle.ini file in the 3dmigoto/Mods folder
# (Doesn't matter in which folder it is as long as it's inside the 3dmigoto/Mods folder)

# USAGE:
# Run this script in a folder which contains the merged.ini or any .ini with variants/skins cycling
# You need to tag your NSFW folders manually renaming and adding 'NSFW', if not, the script ignores it.
# Example: "Raiden Shogun - Skimpy Attire NSFW", "Faruzan NSFW - Bikini", ...

# BEHAVIOR:
# This script will automatically modify your .ini file (only in the folder this scripts is in).
# It ignore the .ini if contains "disabled" in name

# It adds a cycle $swapvarNSFWoff at the same Key Input as $swapvar
# $swapvarNSFWoff cycles through SFW skins only when nsfw toggle is disabled
# When NSFW is OFF, it will override $swapvar with this sfw cycle $swapvarNSFWoff

# Example skin folders:
#   Shogun - Armor
#   Shogun - Cyberpunk
#   Shogun - Bikini NSFW
#   Shogun - Skimpy Attire NSFW

# Example input code in .ini:
#   [Constants]
#   global persist $swapvar = 0
#   global $active

#   [KeySwap]
#   condition = $active == 1
#   key = .
#   back = ,
#   type = cycle
#   $swapvar = 0,1,2,3,4
#   $swapvarNSFWoff = 0,1,2

#   [Present]
#   if ($active == 1 && $\NSFWtoggle\nsfw == 0)
#       $swapvar = $swapvarNSFWoff   
#   endif


# NOTE: I seriously recommend to use the Toggle Using Namespaces Script to merge skins before running this script:
# https://gamebanana.com/tools/15681

import os
import argparse
import shutil
import json
from colorama import just_fix_windows_console
from termcolor import colored
just_fix_windows_console()

watermark = ";NSFW Filter added by NSFW ON/OFF Toggle Script, by Freyzer (https://gamebanana.com/tools/16145)\n"

ignored_file_terms = ["disabled", "desktop"]
ignored_folder_terms = ["disabled"]

class Config:
    vanilla: bool
    namespace: str
    var_name: str
    
    def __init__(self, vanilla, namespace, var_name):
        self.vanilla = vanilla
        self.namespace = namespace
        self.var_name = var_name

class Skin:
    name: str # Folder name
    folder_path: str # Folder path
    original_index: int # Initial Index in merged.ini
    cycle_order: int # Order in which original_index is going to be in skin cycle
    nsfw: bool # Have NSFW in name?
    vanilla: bool
    
    def __init__(self, name, folder_path, index, vanilla = False):
        self.name = name
        self.folder_path = folder_path
        self.original_index = index
        self.nsfw = "nsfw" in name.lower()
        self.vanilla = vanilla
        self.cycle_order = index
    
    def __str__(self) -> str:
        if self.nsfw:
            return colored(f"\t {self.original_index}:  {self.name}", 'light_red')
        elif self.vanilla:
            return colored(f"\t {self.original_index}:  {self.name}", 'green')
        else:
            return colored(f"\t {self.original_index}:  {self.name}", 'light_green')

def main():
    args = parse_args(argparse.ArgumentParser(description="Add a NSFW toggle to skip NSFW skins"))
    
    yes_to_all = args.yes
    
    # Root folder
    root = args.root
    if (not root or not os.path.exists(root)):
        root = os.path.abspath(".") # Default to current directory
    
    # If UNDO Mode -> Undo and exit
    if args.undo:
        undo(root)
        input("\nPress any key to exit")
        return
    
    # Config file
    config = parse_config_file(args.config_file_route, args)
    
    # Config variables
    vanilla_included = config.vanilla
    # vanilla_index = int(args.vanilla_index)
    
    # ========================================================================================
    print(colored("\n\t 🥵 Genshin and HSR NSFW ON/OFF Skin Toggle Script ♻️ \n", 'magenta'))
    
    # Get .ini file
    ini_file = get_ini(root)
    if not ini_file:
        print(colored(f"No .ini file in directory {root} 😢\n", 'red'))
        if (not yes_to_all):
            input("\nPress any key to exit")
        return
    
    ini_file_name = os.path.basename(ini_file)

    # Check if it has been previously executed to undo it beforehand or cancel it
    if already_done(ini_file):
        print(f'''
{colored(f"{ini_file_name} already has the NSFW ON/OFF Toggle", 'light_red')}

Do you want to redo it?
(It's going to replace it with the backup {backup_prefix + ini_file_name} and repeat the process again)
            ''')
        
        # If user wants to repeat the process -> undo and continue
        # If not -> exit
        if yes_to_all or ask_confirmation("Repeat the process?"):
            undo(root)
        else:
            return

    print(f'''
            It's not Safe To Work alone, take this! ✨
This script adds a filter to your skins that you can toggle with key 'n' 🔃

{colored(ini_file_name, 'light_blue')} is going to be modified 
''')
    
    # Get skin cycle from .ini file
    cycle = get_ini_inputs(ini_file)
    
    # Get all folders (skins)
    folders = get_folders(root)
    if not folders:
        print(colored(f"No folders in directory {root} ??? 🫨\nI expect each folder containing a skin...", 'red'))
        return
    
    # Get Skins by cycle
    skins = []
    
    # Vanilla Skin
    if (vanilla_included):
        skins.append(Skin("Vanilla", "", 0, True))
    
    for i, folder in enumerate(folders):
        # If vanilla, Skins start at 1
        index = i + 1 if vanilla_included else i
        if (index in cycle):
            skins.append(Skin(os.path.basename(folder), folder, index))

    # NSFW Skins
    skins_NSFW = list(filter(lambda skin: skin.nsfw, skins))
    num_NSFW = len(skins_NSFW)

    # SFW Skins
    skins_SFW = list(filter(lambda skin: not skin.nsfw, skins))
    num_SFW = len(skins_SFW)
    
    print_skin_list(skins)
    
    # Check if NSFW skins are found
    if num_NSFW == 0:
        print(colored(f"\nNo NSFW skins found... 🤔", 'red'))
        print(f"Make sure to rename the folders that you want to be NSFW ('NSFW' must be in folder name)")
        if (yes_to_all): return
        select_nsfw_skins(skins)
        print_skin_list(skins)
    
    # If there's no Vanilla Skin and there's no SFW skin to swap to,
    # ask if the user wants to add the vanilla skin nevertheless
    if num_SFW == 0 and not vanilla_included:
        print(colored(f"\n\tNo SFW skins found... 🤔", 'red'))
        print(f"Make sure to have at least 1 SFW skin in the folder to swap to it when NSFW is OFF")
        # Vanilla depends in the merge script used.
        # I can't assume it's the first skin, cause 0 could be the first NSFW skin
        
        return
        
        # If don't want Vanilla, it will only be NSFW skins
        # NSFW toggle does not make sense then -> Cancel
        # if not yes_to_all and not ask_confirmation("Do you want to add Vanilla?"):
        #     return
        # else:
        #     vanilla_included = True
        #     skins.insert(0, Skin("Vanilla", "", 0, True))
        #     skins_SFW = [skins[0]]
        #     num_SFW = 1


    # Have to confirm the input
    # confirm = False
    
    # while not confirm:
    #     print_skin_list(skins)
        
#         # Order of merge. Default: Alphabetical order (listed)
#         # The user can change it entering a new order like "0 1 4 2"
#         print(f'''
# This script will merge using the order listed above
# (0 is the default the mod will start with, and it will cycle 0,1,2,3,4,0,1...etc)

# Press {colored('ENTER to continue', 'light_yellow')}

# {colored('Or enter a new cycle order', 'yellow')} if you want to change it
# (Enter it as a space separated list. Example: 0 1 4 2)
# ''')
        
        # new_cycle = None

        # # Ask user a valid Cycle. Repeat until cycle is valid
        # if not yes_to_all:
        #     new_cycle = ask_indices(skins)

        # # If no cycle input -> Default: all skins cycle (vanilla depends on argument -nv and -v)
        # if not new_cycle:
        #     new_cycle = map(lambda skin: skin.original_index, skins)
        # else:
        #     new_cycle = map(int, new_cycle.split(" "))
        
        # # Reset cycle order
        # for skin in skins:
        #     skin.cycle_order = -1
        
        # # Set cycle order to each skin
        # for i, cycle_index in enumerate(new_cycle):
        #     skin = list(filter(lambda skin: skin.original_index == cycle_index, skins))[0]
        #     skin.cycle_order = i
        
        # skins_selected = list(filter(lambda skin: skin.cycle_order != -1, skins))
        # skins_selected.sort(key=lambda skin: skin.cycle_order)
        
        # print()
        # print(f"Your {colored('cycle order', 'yellow')} will be:")
        # print(print_skin_list(skins_selected))
        # print()
        
        # num_sfw_skins = len(list(filter(lambda skin: not skin.nsfw, skins_selected)))
        # num_nsfw_skins = len(list(filter(lambda skin: skin.nsfw, skins_selected)))
        
        # if (num_sfw_skins == 0 or num_nsfw_skins == 0):
        #     print(colored(f"🚨 Your cycle has no {'SFW' if num_sfw_skins == 0 else 'NSFW'} skins... 🚨", 'red'))
        #     print(f"Make sure to include at least 1 NSFW skin and 1 SFW skin in your cycle (it can be the Vanilla skin)")
        #     input("\n")
        #     continue
        
        # if not yes_to_all:
        #     confirm = ask_confirmation("Is it correct?")
        # else:
        #     confirm = True
    
    # Save backup before modifying
    save_backup_ini(ini_file)
    
    # Edit .ini file
    edit_ini(ini_file, skins, config.namespace, config.var_name)
    
    print()
    print(colored("NSFW ON/OFF Toggle added to your .ini file!!", "green"))
    
    # New Behaviour => New cycle is assigned and nsfw filter can be toggled
    print(f'''
Press 'n' in game to enable/disable 🔃 NSFW skins

Remember! You need the {colored('nsfw_toggle.ini', 'yellow')} in /Mods folder to toggle NSFW.

If you want to change the NSFW toggle key 'n':
    Change it in the {colored('nsfw_toggle.ini', 'yellow')} and save it

(Always reload mods with F10 to apply changes ♻️)

If you want to UNDO this ↩️  -> run the script with the -u flag
''')
    if not yes_to_all:
        input(colored("Press any key to exit", 'red'))


# ============================================ UTILS ============================================

def print_skin_list(skins: list[Skin]):
    sfw_skins = list(filter(lambda skin: not skin.nsfw, skins))
    nsfw_skins = list(filter(lambda skin: skin.nsfw, skins))
    print("👕 Skins:")
    print(f"{colored(f'🟢 SFW: {len(sfw_skins)}', 'light_green')}")
    print(f"{colored(f'🔴 NSFW: {len(nsfw_skins)}', 'light_red')}")
    print("\n".join(map(str, skins)))

# Ask the user a 'Y' or 'N'
# If neither 'Y' or 'N' is written -> ask again
def ask_confirmation(message):
    confirmed = False
    while not confirmed:
        userInput = input(colored(f"{message} ( Y / N )", 'yellow'))
        confirmed = (userInput.lower() == 'y' or userInput.lower() == 'n')
    return userInput.lower() == 'y'

# ============================================ Skin CYCLE ============================================
# Ask for a cycle until it's valid or empty
def ask_indices(skins: list[Skin]):
    # If empty it's a valid cycle (default), so start with invalid cycle
    indices = "not_assigned"

    while indices and not is_indices_valid(indices, skins):
        indices = input("\n").strip()

        if indices and not all_is_number(indices):
            print(colored(f"\nInvalid format. (Valid Example: 0 1 4)", 'red'))
        
        elif indices and not in_range(indices, skins):
            print(colored(f"\nInvalid numbers. You must enter skins in this range is 0-{len(skins)-1}", 'red'))

    if not indices:
        return indices
    
    return list(map(int, indices.split(' ')))

# Valid cycle checkers
def is_indices_valid(cycle, skins: list[Skin]):
    return all_is_number(cycle) and in_range(cycle, skins)

def all_is_number(cycle):
    return all(map(is_number, cycle.split(' ')))

def in_range(indices, skins: list[Skin]):
    try:
        indices = map(int, indices.split(' '))
        
        for index in indices:
            # Si no encuentra skin con ese índice -> índice inválido
            skins_with_index = list(filter(lambda skin: skin.original_index == index, skins))
            if len(skins_with_index) == 0:
                return False
        
        return True
    except:
        return False

def is_number(num):
    try:
        int(num)
        return True
    except:
        return False

def select_nsfw_skins(skins: list[Skin]):
    print(f"Select the NSFW skins from the list")
    print(f"Write a list of indices separated by spaces (Example: 0 1 2 5)")
    
    nsfw_indices = []
    
    # Ask the user which skins are NSFW skins
    # Will ask till there's at least one NSFW skin and one SFW skin
    while (not nsfw_indices or len(nsfw_indices) >= len(skins)):
        nsfw_indices = ask_indices(skins)
        if (not nsfw_indices or len(nsfw_indices) >= len(skins)):
            print(colored(f"\nYou must have at least 1 NSFW skin and 1 SFW skin", 'red'))
    
    # Update NSFW skins
    for skin in skins:
        if skin.original_index in nsfw_indices:
            skin.nsfw = True
    
    print("\n")
    print("Skins Updated")

# ============================================ READ .ini ============================================

# Get first not 'DISABLED' .ini file from current folder
def get_ini(path = "./"):
    for file in os.listdir(path):
        ignore_file = False
        # Ignore file if contains ignored terms
        for ignored_term in ignored_file_terms:
            if ignored_term in file.lower():
                ignore_file = True
        if ignore_file:
            continue
        if os.path.splitext(file)[1] == ".ini":
            return os.path.join(path, file)
        
def get_folders(path = "./"):
    folders = []
    for item in os.listdir(path):
        ignore_item = False
        # Ignore folder if contains ignored terms
        for ignored_term in ignored_folder_terms:
            if ignored_term in item.lower():
                ignore_item = True
                break
        if ignore_item:
            continue
        
        itemPath = os.path.join(path, item)
        if os.path.isdir(itemPath):
            folders.append(itemPath)

    return folders

# Getting ini input cycles
def get_ini_inputs(path = "./merged.ini"):
    with open(path, 'r') as file:
        lines = file.readlines()
        
        # Find index where line have "[KeySwap]"
        startIndex = -1
        endIndex = -1
        for i, line in enumerate(lines):
            if (line[0] != ";" and "[KeySwap]" in line or "[KeySwapvar]" in line):
                startIndex = i
                continue
            
            if (startIndex != -1 and "[" in line):
                endIndex = i
                break
        
        return get_cycle(lines[startIndex:endIndex])

# Extract the cycle from the input block
# Example:
#  [KeySwap]
#  condition = $active == 1
#  key = .
#  back = ,
#  type = cycle
#  $swapvar = 0,1,2
def get_cycle(lineBlock: list[str]):
    for i, line in enumerate(lineBlock):
        if (line[0] != ";" and "$swapvar =" in line):
            cycle = line.split("=")[1].strip()
            return list(map(int, cycle.split(",")))

# Was executed previously?
def already_done(path = "./"):
    lines_checked = 10
    with open(path, 'r') as file:
        for i, line in enumerate(file):
            if i > lines_checked:
                break
            if watermark[0:10] in line:
                return True
    return False


# ============================================ EDIT .ini ============================================
# Edit .ini file
# Example output:
#   [Constants]
#   global persist $swapvar = 0
#   global $active

#   [KeySwap]
#   condition = $active == 1 && $\NSFWtoggle\nsfw == 0
#   key = .
#   back = ,
#   type = cycle
#   $swapvar = 0,1,2

#   [KeySwapNSFW]
#   condition = $active == 1 && $\NSFWtoggle\nsfw == 1
#   key = .
#   back = ,
#   type = cycle
#   $swapvar = 0,1,2,3,4
def edit_ini(ini_path, skins: list[Skin], nsfw_namespace: str, nsfw_varname: str):
    
    nsfw_off_var = "swapvarNSFWoff"
    
    # Skins ordered by CYCLE ORDER if changed
    skins.sort(key=lambda skin: skin.cycle_order)
    
    nsfw_off_skins = list(filter(lambda skin: not skin.nsfw, skins))
    nsfw_on_skins = skins
    
    nsfw_off_indices = list(map(lambda skin: skin.original_index, nsfw_off_skins))
    nsfw_on_indices = list(map(lambda skin: skin.original_index, nsfw_on_skins))
    
    nsfw_off_cycle = ','.join(map(str, nsfw_off_indices))
    nsfw_on_cycle = ','.join(map(str, nsfw_on_indices))
    
    # Start file with watermark
    new_lines = [watermark]
    
    with open(ini_path, 'r') as file:
        lines = file.readlines()

        # Read Input Block and duplicate it after it with NSFW version
        input_block = []
        insideInputBlock = False

        for i, line in enumerate(lines):
            
            # Constants block
            if "[Constants]" in line:
                new_lines.append(line)
                # new_lines.append(f"global persist ${nsfw_off_var} = 0\n")
                continue
            
            # Detect Input Block by '[KeySwap]' in line -> WE ARE IN!!
            if not insideInputBlock and "[KeySwap]" in line or "[KeySwapvar]" in line and not input_block:
                insideInputBlock = True
                input_block.append(line)
                continue
            
            # Inside Key Input Block
            if insideInputBlock:
                # Detect end of input block by header '[' -> WE ARE OUT!!
                if "[" in line:
                    insideInputBlock = False
                    new_lines.append(parse_input_block(input_block, skins, nsfw_namespace, nsfw_varname))
                else:
                    input_block.append(line)
                    continue
            
            # Present block
            if "[Present]" in line:
                # If NSFW is OFF, override $swapvar with $swapvarNSFWoff
                # [Present]
                # if ($active == 1 && $\NSFWtoggle\nsfw == 0)
                #     $swapvar = $swapvarNSFWoff   
                # endif
                # new_lines.append(line)
                # new_lines.append("; If NSFW OFF override $swapvar\n")
                # new_lines.append(f"if ($active == 1 && $\{nsfw_namespace}\{nsfw_varname} == 0)\n")
                # new_lines.append(f"\tpost $swapvar = ${nsfw_off_var}\n")
                # new_lines.append(f"endif\n")
                # new_lines.append(f"\n")
            
                new_lines.append(build_reset_swapvar_condition(skins, nsfw_off_indices[0], nsfw_namespace, nsfw_varname))
                
                # Rest of the file and End
                new_lines += lines[(i + 1):]
                break
            
            new_lines.append(line)

    file = open(ini_path, 'w')
    file.write("".join(new_lines))
    file.close()

# Convert Input Block into 2 Input Blocks
# One for NSFW OFF and one for NSFW ON
def parse_input_block(block, skins, nsfw_namespace, nsfw_varname, forward_key = '.', back_key = ','):
    # CONDITIONS
    nsfw_off_condition = f" && $\\{nsfw_namespace}\\{nsfw_varname} == 0\n"
    nsfw_on_condition = f" && $\\{nsfw_namespace}\\{nsfw_varname} == 1\n"
    
    nsfw_off_skins = list(filter(lambda skin: not skin.nsfw, skins))
    
    nsfw_off_indices = list(map(lambda skin: skin.original_index, nsfw_off_skins))
    nsfw_on_indices = list(map(lambda skin: skin.original_index, skins))
    
    nsfw_off_block = []
    nsfw_on_block = []
    
    # NSFW OFF
    for i, line in enumerate(block):
        newline = line
        
        if "condition" in line:
            newline = line.split("\n")[0] + nsfw_off_condition
        # elif "key" in line:
        #     newline = f"key = {forward_key}\n"
        #     if not "back" in block[i+1]:
        #         newline += f"back = {back_key}\n"
        # if "back" in line:
        #     newline = f"back = {back_key}\n"
        elif "$swapvar" in line:
            newline = "$swapvar = " + ",".join(map(str, nsfw_off_indices)) + "\n"
        
        nsfw_off_block.append(newline)
    
    # NSFW ON
    for i, line in enumerate(nsfw_off_block):
        newline = line
        
        if "[Key" in line:
            newline = line.split("]")[0] + "NSFW]\n"
        elif "condition" in line:
            newline = line.split("\n")[0][:-1] + "1\n"
        elif "$swapvar" in line:
            newline = "$swapvar = " + ','.join(map(str, nsfw_on_indices)) + "\n"
        
        nsfw_on_block.append(newline)
    
    return "".join(nsfw_off_block) + "\n" + "".join(nsfw_on_block)

# [Present] Run each frame
# If the character have a NSFW skin and NSFW is OFF the cycle is RESET to a SFW skin 
#
# Example:
# [Present]
# if ($active == 1 && $\NSFWtoggle\NSFW == 0 && ($swapvar == 3 || $swapvar == 4))
#   $swapvar = 0
# endif
#
# '$active == 1' is to avoid changing ALL NSFW skins, only the ones active are changed.
# (There's no need to change ALL if you are not going to show them)
def build_reset_swapvar_condition(skins: list[Skin], nsfw_off_default_index, nsfw_namespace: str, nsfw_varname: str):
    
    # Condition with all NSFW skins concatenated
    nsfw_skins = filter(lambda skin: skin.nsfw, skins)
    nsfw_indices = list(map(lambda skin: skin.original_index, nsfw_skins))
    
    swapvarCondition = " || ".join(map(lambda num: f"$swapvar == {str(num)}", nsfw_indices))
    return f'''
[Present]
if ($active == 1 && $\\{nsfw_namespace}\\{nsfw_varname} == 0 && ({swapvarCondition}))
    $swapvar = {nsfw_off_default_index}
endif

'''

# ============================================ BACKUP ============================================

backup_prefix = "DISABLED_BACKUP_NSFWfilter_"

def save_backup_ini(ini_path):
    backup_name = backup_prefix + os.path.basename(ini_path)
    folder_path = os.path.dirname(ini_path)
    shutil.copy(ini_path, os.path.join(folder_path, backup_name))
    
    folder = os.path.basename(folder_path)
    file = os.path.basename(ini_path)
    print(f"\nBackup created: {colored(f'{folder}/{file}', 'light_blue')} -> {colored(f'{folder}/{backup_name}', 'light_cyan')}")
    
def undo(root = "./"):
    ini_file = get_ini(root)

    if not ini_file:
        print(f"No .ini file in directory {root}")
        return
    
    backup_name = backup_prefix + os.path.basename(ini_file)
    backup_path = os.path.join(root, backup_name)
    
    if not os.path.exists(backup_path):
        print(colored(f"Backup file not found: {backup_path}", 'red'))
        return
    
    folder = os.path.basename(root)
    file = os.path.basename(ini_file)
    shutil.move(backup_path, ini_file)
    print(f"Backup restored: {colored(f'{folder}/{backup_name}', 'light_cyan')} -> {colored(f'{folder}/{file}', 'light_blue')}\n")


# ============================================ CONFIG ============================================

# Script Args in CMD
def parse_args(parser):
    parser.add_argument("-y", "--yes", action="store_true", help="ejecuta TODO por defecto (para automatizar)")
    parser.add_argument("-r", "--root", type=str, help="Location where the .ini is")
    parser.add_argument("-c", "--config-file-route", type=str, default="./NSFW_Toggle_config.json", help="Config file route (.json)")
    parser.add_argument("-u", "--undo", action="store_true", help="run the script in delete mode")
    parser.add_argument("-v", "--vanilla", action="store_true", help="Vanilla skin included (default: False)")
    # parser.add_argument("-vi", "--vanilla-index", type=str, default="0", help="Vanilla outfit index (default: 0)")
    parser.add_argument("-ns", "--namespace", type=str, default="NSFWtoggle", help="nsfw namespace where variable $nsfw is located (default: NSFWtoggle)")
    parser.add_argument("-var", "--var_name", type=str, default="nsfw", help="nsfw variable name (default: nsfw)")
    return parser.parse_args()

def parse_config_file(config_file_route, args):
    # Config file
    config_file = config_file_route
    config = Config(args.vanilla, args.namespace, args.var_name)
    
    # Config File has priority over arguments
    if os.path.exists(config_file):
        # Check config file
        try:
            with open(config_file, 'r') as file:
                config_dict = json.loads(file.read())
                print(colored(f"Config file {config_file} loaded", 'green'))
                
                # Assign args values if not in config
                if "namespace" in config_dict:
                    config.namespace = config_dict["namespace"]
                if "var_name" in config_dict:
                    config.var_name = config_dict["var_name"]
                if "vanilla" in config_dict:
                    config.vanilla = config_dict["vanilla"]
        except FileNotFoundError as e:
            # Config File not Found
            print(colored(f"Config file {config_file} not found", 'red'))
    
    return config



if __name__ == "__main__":
    main()