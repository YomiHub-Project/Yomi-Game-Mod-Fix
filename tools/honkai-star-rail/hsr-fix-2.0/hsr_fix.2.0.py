# HSR 2.0 Fix
# V2-a - Transparency
# 
# Written by Petrascyll
# Heavily inspired by SilentNightSound's and LeoTorreZ's genshin fix scripts
# and Sora_'s hsr fix script
# 
# Speical thanks for DankDC and TacoDyr for help with testing
#
####################################################################################
#                 !PGG57YPPPPGGGGGGGP5GGGPPPPPPGPPGGGGPJPY:^?7!~::7:......         #
#               .75GG5?5P5PGGGGGGGGGG5PGGGPPPPPPG5PGGGGPY5G^ .^^~^:........        #
#              .J5GG5?PP5PPGGGGGGGGGG5PGGGPPPPPGGG5PGGGGGY5P7. ^J!:.........       #
#             .J5PG5?P55G5PGGGGGGGGGG5PGGGPPGPPGGBBYGGGGGGYY#Y: :^~ ........:.     #
#             ?P#BP?P55GP5GGGGGGGGGGG55GGGP5GGGPG#&5G#GGGGGYPB5~ .!. .........     #
#            !YB#GYPGP&B5GBGGGGGGGGGGP5BGGBYPBBB#&&BY&GGGGGGYPB5!..^  .......:     #
#           ^JYGG5YBP##PG##BBGGGGGB#&GY&&#&55#&&&&&&5G#GGPPGP7GG5!..:  ........    #
#          .7JPGPJPPYGPYGGGGGGGPPGGGG5?BBBBPJB&BGGB#GJ#GGG5PGJPPBY^^~^. ..:~~^.    #
#          ~?YGGYYG55P55PPPPPPG55GPPG55YGPPP?GGGGGGGP?BGGGP5G5YGGBY~7??^ :7777~.   #
#         .?YPGG?5PJ5PYYPPPPPPGJYGPPGYBYPPPP?5GGGGGGG?YGGGGJ5P75PGB?!JJJ~JYJ???:   #
#         ^?5GGP?P57JPJJYPPPPPPJYPPPPY##YPPPJJGGGGGGGY?PGGGP?P7777???7!5P5J?YY!:.  #
#         !JPGG5?P?5YP???PPPPPPP5PPPPY&@B5PP5!PGGGGGG57PGGGGY7!^~!7?Y55&&P5YJ7!^.  #
#        .7YGGGJ?J5@#5YP?JPPPP5GGPP5PY#&&G5PP7YGGGGGGP7YGGGG5~^^!77J5B@&&&&PJYJ?~  #
#        .?5GGG?7!B##5YB575PPPPB&PP5Y5&@@@&PP57PGGGGGG?7PGPPG5~!!!7?55G&&#&GJ??!^  #
#        .JPGGG7^!~.:::?J?5PGGP#@#PPJY#&&&&&GP?JGGGGGGJ7JPPPPP77??!7?7?55?J5YJ!:.  #
#        :JPPGP?J&&~~~!5Y#&&&&#&@@#BPYY?!~~!!^7!YPGGGGJ775P55P577!!?JYJ~?YJJ??7~   #
#        ^JPPPP?P&@BBBBP&@@@@@@@@@@@@@&G^^:::YJ5JYPPPP577?55J55Y~~7777^::^7?777^   #
#       :^?55PP?#@&&&@@@@@@@@@@@@@@@@@@@GBGPG5G@G75GPPPJ!7?5YJ5J^~~!7Y.::..^!!~    #
#      .~~!Y55P?B@@@@@@@@@@@@@@@@@@@@@@@@&@&#B@&GJ7JPPPP?!!?5Y?JJ!~7JG:.:: .^^.    #
#      ..^~?55PYG@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@#5P775PP5?!!7JY??7!!7G:..~~.:.     #
#        ^^!Y555Y@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@PGB57!7J55Y7!!7J?!~!!7....!^^?     #
#        .:.!Y55?B@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@PGG5Y5?!77JYY?7!!7!!!!...^.J!      #
#         ^ .!Y5YJB@@@@@@@@@@@@@@@@@@@@@@@@@@@@#PGGYPGPY?!~~!7JJ?77!!~.~.^ :!      #
#         . .7!J5J7#&@@@@@@@@@@@@@@@@@@@@@@@@@@GGGP5GGGG?~~~~~YPPP5Y7::  :  :.     #
#           ^J?77JJ#?P&@@@@@@@@@@@@@@@@@@@@@@&#5GG5PGGGP!~~~~~?PGGGGP:~  ..  :     #
#           7????!?J777Y#@@@@@@@@@@@@@@@@&&###5PGP5GGGG5~~~~~~75GGGG?:7  .:  .     #
#          ^????7~B5!!!!7JG&@@@@@&&&&########B5GGYGGGGG?~~~~~~!?PGGP:~J  .J.       #
#         .7????!!#?!!!!!!!7?JJB#############PPGPPGGGGP~~~~~~~~7JPG!:75  .~        #
#         !7???7~?B!!!!!!!!!!!~P#########BG5?JGP5GGGGGJ~~~~~~~~!7YP:^?P            #
#        :777??!~7J!!!!!!7!!!!^^G#BGGP5J7~^:^5G5PGGGGP~~~~~~~~~~7?!:^?G.           #
#       .7!7777~!!!!!!!!^~!!7Y57BB7^^:^^~!J5YGPYGGGGG?~~~~~~~~!~!7.!!?G^           #
#       ~~77!7!~!!7!!!~..7P#&@&BG#G5Y5JGB&&B5PJ5GGGGP~~~~~~~~~!!~!^Y5?P?           #
#      ^!~7!!7~!!77!!^..?&@@@@PB#P&&@@@@&G77P5?PPPPG7^~!~~~~~~!!!~!!?7Y5           #
#     .!~!!!7~~!!!!!~..7&&@@@@YPB#@@@@@B7:.YP?JPPPG5...:~!~~~!!!!~~!77JG.          #
#     !~~!!!!~~J^:::..!&@&#@@&JG@@@@@B!:..^PY75PPPG! .. .:~!~!!!!!!~!77P!          #
#    ^!~!!!!~~7!::...~#@@@B&@PP&@@@#7:....7P7JPPPPY........^~!77!!7!~!7JP          #
#   :!~!~!~!~75:^::.^#@@@@@@@&@@@&J::....:57~5PPPP~:^:::.....:!777!7!~!!P^         #
#   !~!~!~~~~7^::::.P&@@@@@@@@@@B!::.....7Y:?PPPP?..:~?5PG###P~~77777!~~?Y         #
#  ~~~~!~~!~Y~:::::Y&&@@&@@@@@&Y^::.....^5^^555PPJ5B&@@@&5#&5?!?777!77~~~5~        #
# ^!~~~~~!~~::~:::?@@@@@&&&@&5~::::...::?7:?555PP@@#&&&G~:G&J.:P?77777^~~?P.       #
# !~~~~~!~!..^^::^&@@@@@@@BY~:::::.:::^!J~~Y5555B&##&&&&&#@@&~^GY77777^~~~5Y       #
# ~~~~~!~~. ^^:::G@@@@@@#J^:::::::^^^:^JG&J55555&&&@@@@@@@@@&J~PY77777~^!~7G~      #
####################################################################################


import os
import re
import time

target_version = float('2.0')


def main():
    print(f'Started: targeting HSR v{target_version}')

    # Globally initialize flat_hashes dict since I can't bother
    # to pass it as a parameter to each method that needs it.
    global flat_hashes
    flat_hashes = flatten_dict(hashes, sep='/')
    print('Flattened Hashes')
    process_folder(os.getcwd())
    input('Done. Press any button to quit.')

# SHAMELESSLY (mostly) ripped from genshin fix script
def process_folder(folder_path):
    for filename in os.listdir(folder_path):
        if filename.upper().startswith('DISABLED') or 'DESKTOP' in filename.upper():
            continue

        filepath = os.path.join(folder_path, filename)
        if os.path.isdir(filepath):
            process_folder(filepath)
        elif filename.endswith('.ini'):
            with open(filepath, 'r') as ini:
                ini_content = ini.read()
            update_ini(ini_content, filepath)
            print()


def update_ini(ini_content, ini_fullpath):
    print(f'Reading {ini_fullpath}')
    character, confidence = find_ini_character(ini_content)
    if character:
        print(f'\tCharacter: {character} ({confidence:.2%})')
    else:
        print('\tFailed to recognize character')
        print('\tSkipping')
        return 
    
    # We may not have a dump for a character at v1.8 since the hashes
    # of v1.6 were the same so the character did not get redumped
    # until v2.0 where they did change
    # Pick the hashes of the highest version thats at most the target version
    available_versions = [float(v) for v in hashes[character]]
    available_versions.sort()
    chosen_version = available_versions[0]        
    for version in available_versions:
        print(f'\t\t\tv{version} hashes available')
        if version <= target_version:
            chosen_version = version

    # Object could've been split into more parts from one version
    # to the next (v1.6 -> v2.0)
    critical_mapping, ran_as_expected = compare_ini_object_indexes(ini_content, str(chosen_version), character)
    if ran_as_expected and len(critical_mapping) > 0:
        ini_content = update_ini_object_indexes(ini_content, critical_mapping)

    hash_diff = set([])
    if ran_as_expected:
        # Swap hashes
        hash_diff = compare_ini_hashes(ini_content, str(chosen_version))
        for (old, new) in hash_diff:
            # this has room for improvment...
            ini_content = ini_content.replace(old, new)

    # Only backup and update ini if something actually changed
    if ran_as_expected and (
           len(hash_diff) > 0
        or len(critical_mapping) > 0
    ):
        basename = os.path.basename(ini_fullpath).split('.ini')[0]
        dir_path = os.path.abspath(ini_fullpath.split(basename+'.ini')[0])
        backup_filename = f'{basename}.Backup_{int(time.time())}.txt'
        backup_fullpath = os.path.join(dir_path, backup_filename)

        try:
            os.rename(ini_fullpath, backup_fullpath)
            print(f'\tCreated Backup: {backup_filename} at {dir_path}')
            with open(ini_fullpath, 'w') as updated_ini:
                updated_ini.write(ini_content)
            print(f'\tUpdates applied')
        except Exception:
            print(f'Failed to write changes to {ini_fullpath}')
    else:
        print('\tNo changes applied')
        print(f'\t{ini_fullpath} untouched')

# --------------------------------------------------------------------------------------------------------------- #
# --------------------------------------------------------------------------------------------------------------- #

def compare_ini_object_indexes(ini_content, target_version, character):
    # Find out how many parts are currently present in ini for each object
    # Compare against target_version parts per object
    # Compensate
    # Profit
    print('\tComparing Object indexes')

    # please don't judge the "+ '\n['" ugly hack to match the last section
    # I'm sick of stepping through the regex debugger and this unironically
    # works perfectly with no performance hit
    # Each section is a tuple: (full_match, title, content)
    all_sections = re.findall(section_pattern, ini_content + '\n[')
    object_indexes = {}
    critical_lines = {}
    critical_mapping = {}

    for _, _, content in all_sections:
        stripped_lines = [l.strip() for l in content.splitlines()]
        hash = [
            l.split('=')[1].strip() for l in stripped_lines
            if 'hash' in l and not l.startswith(';')
        ]
        first_index = [
            l.split('=')[1].strip() for l in stripped_lines
            if 'match_first_index' in l and not l.startswith(';')
        ]
        if len(hash) == 0 or len(first_index) == 0: continue
        hash, first_index = hash[0], first_index[0]

        # I only want the lines relevant from the section content to later paste
        # into a new ib section with the updated index
        # Transferable: ps-t# = ..., ib = ..., run = ...
        # Non-Transferable: hash = ..., match_first_index = ...
        transferable_lines = [
            line for line in stripped_lines
            if (
                (line != '') and
                (not line.startswith('hash')) and
                (not line.startswith('match_first_index'))
            )
        ]

        if hash not in object_indexes:
            object_indexes[hash] = []
            critical_lines[hash] = {}
        critical_lines[hash][int(first_index)] = transferable_lines
        object_indexes[hash].append(int(first_index))
    
    for hash in object_indexes:
        path = find_hash_path(hash)
        if not path:
            print(f'\t\tUnknown IB hash {hash}')
            continue

        version = path.split('/')[1]
        part = path.split('/')[2]
        assert(character == path.split('/')[0])

        expected_object_indexes = hashes[character][version][part]['object_indexes']
        target_object_indexes = hashes[character][target_version][part]['object_indexes']
        
        # Need to compare **ordered** list content
        object_indexes[hash].sort()
        expected_object_indexes.sort()
        target_object_indexes.sort()

        if expected_object_indexes != object_indexes[hash]:
            print('\t\tIni contains unexpected objected indexes: ')
            print(f'\t\t\tExpected {part} indexes: {expected_object_indexes}')
            print(f'\t\t\tActual {part} indexes: {object_indexes[hash]}')
            print('\t\tUpdating unexpected object indexes to target object indexes not supported.')
            print('\t\tPlease only run this script on the original unmodified .ini!')
            return {}, False
        
        # Object indexes must be updated
        if object_indexes[hash] != target_object_indexes:
            if len(object_indexes[hash]) > len(target_object_indexes):
                print('Updating from a higher number of object indexes to a smaller is unsupported')
                print(f'Actual {part} indexes: {object_indexes[hash]}')
                print(f'Target {part} indexes: {target_object_indexes}')
            else:
                print(f'\t\t- {part} Object indexes mismatch')
                print(f'\t\t\tActual {part} indexes: {object_indexes[hash]}')
                print(f'\t\t\tTarget {part} indexes: {target_object_indexes}')

                # find_matching_index_map() returns a dict that maps each index of the
                # current version to the index with a matching texture assignment
                # of the target version
                current_to_target_index_map = find_matching_index_map(character, version, part, target_version)
                if not current_to_target_index_map:
                    print(f'\t\tFailed to figure out object index mapping')
                    return {}, False

                # Dict Key/Value Swap
                # Map Matching Target to Current Index
                ttc_index_map = {v: k for k, v in current_to_target_index_map.items()}
                
                # AHHHHH I shouldve renormalized types after the sort
                critical_mapping[hash] = {
                    target_index: 
                        'ib = null' if str(target_index) not in ttc_index_map
                        else '\n'.join(critical_lines[hash][int(ttc_index_map[str(target_index)])])
                    for target_index in target_object_indexes
                }

                print(f'\t\t\tv{version} Texture Assignment')
                for index in object_indexes[hash]:
                    texture_assignment = hashes[character][version][part]['texture_hashes'][str(index)]
                    print(f'\t\t\t\t{index}\t{texture_assignment}')

                print(f'\t\t\tv{target_version} Texture Assignment')
                all_target_texture_assignments = hashes[character][target_version][part]['texture_hashes']
                for index, texture_assignment in all_target_texture_assignments.items():
                    print(f'\t\t\t\t{index}\t{texture_assignment}')
                
        else:
            print(f'\t\t+ {part} Object indexes match')
            print(f'\t\t\tActual {part} indexes: {object_indexes[hash]}')
            print(f'\t\t\tTarget {part} indexes: {target_object_indexes}')


    if len(critical_mapping) > 0:
        print(f'\t\tCritical Line Mapping')
        for hash in critical_mapping:
            path = find_hash_path(hash)
            part = path.split('/')[2]
            print(f'\t\t\t{hash}: {part}')
            for i, l in critical_mapping[hash].items():
                print(f'\t\t\t\t{i}\t=>\t{l.encode("utf-8")}')

    return critical_mapping, True


def update_ini_object_indexes(ini_content, critical_mapping):
    title_anchors = {}

    # Redundant FIXME later...
    all_sections = re.findall(section_pattern, ini_content + '\n[')
    for full_match, title, content in all_sections:
        stripped_lines = [l.strip() for l in content.splitlines()]
        hash = [
            l.split('=')[1].strip() for l in stripped_lines
            if 'hash' in l and not l.startswith(';')
        ]
        first_index = [
            l.split('=')[1].strip() for l in stripped_lines
            if 'match_first_index' in l and not l.startswith(';')
        ]
        if len(hash) == 0: continue
        else: hash = hash[0]

        if hash in critical_mapping:
            if len(first_index) == 0:
                # Main IB Section: Set anchor to later insert new sections after it
                title_anchors[hash] = title
            else:
                # Partial IB Section: Delete it
                ini_content = ''.join(ini_content.split(full_match))


    alpha_class = [
        'A', 'B', 'C', 'D',
        'E', 'F', 'G', 'H',
        'I', 'J', 'K', 'L',
        'M', 'N', 'O', 'P'
    ]
    for hash in critical_mapping:
        split_path = find_hash_path(hash).split('/')
        character, part = split_path[0], split_path[2]

        if hash not in title_anchors:
            # huh... this ini's probably already fucked....
            # Set anchor to first section
            anchor = all_sections[0][1]
        else:
            # The titles of the main IB and partial IB sections must share
            # the same first few character? Don' ask me why
            # We must guarantee this:
            old_ib_title = title_anchors[hash]
            new_ib_title = f'TextureOverride{character}{part.capitalize()}IB'
            ini_content = edit_title_of_section(ini_content, old_ib_title, new_ib_title)
            anchor = new_ib_title

        for i, (index, lines) in enumerate(critical_mapping[hash].items()):
            new_title = f'TextureOverride{character}{part}{alpha_class[i]}'
            ini_content = add_section_after_title(
                ini_content,
                title=anchor,
                new_section=(
                    f'\n[{new_title}]\n'+
                    f'hash = {hash}\n'+
                    f'match_first_index = {index}\n'+
                    lines+'\n'
                )
            )
            anchor = new_title

    return ini_content

def get_ini(folderpath):
    ini_content = None
    ini_filepath = [p for p in os.listdir('.') if p.endswith('.ini')]
    if len(ini_filepath) > 0:
        ini_filepath = ini_filepath[0]
        ini_fullpath = os.path.join(folderpath, ini_filepath)
        with open(ini_fullpath, 'r') as ini: ini_content = ini.read()
    return ini_content, ini_fullpath

def flatten_dict(d, parent_key = '', sep = '.'):
    # Get flat, get flat, get flat!
    items = []
    for k, v in d.items():
        new_key = parent_key + sep + k if parent_key else k
        if isinstance(v, dict):
            items.extend(flatten_dict(v, new_key, sep=sep).items())
        else:
            items.append((new_key, v))
    return dict(items)

def find_ini_character(ini):
    # Some hashes are used by multiple characters and there's
    # nothing stopping modders from modding random stuff in a 
    # character ini so instead of blindly believing that the
    # first hash I recognize belongs exclusively to a certain
    # character, I will pick the character that has the most
    # hashes used in the ini 
    character_count = {}
    likely_character = (None, 0)

    ini_hashes = re.findall(r'hash\s*=\s*([A-Fa-f0-9]*)', ini)
    if len(ini_hashes) == 0:
        return likely_character
    
    for ini_hash in ini_hashes:
        path = find_hash_path(ini_hash)
        if path:
            char = path.split('/')[0]
            if char not in character_count:
                character_count[char] = 0
            character_count[char] += 1

            if character_count[char] > likely_character[1]:
                likely_character = (char, character_count[char])


    # Pick character that matched the most times
    return likely_character[0], (likely_character[1]/len(ini_hashes))

def find_hash_path(target_hash):
    for path, hash in flat_hashes.items():
        if (
            (type(hash) is list and target_hash in hash)
            or (target_hash == hash)
        ):
            return path
    return None

def compare_ini_hashes(ini, target_version):
    print(f'\tComparing ini hashes against v{target_version} hashes:')
    ini_hashes = re.findall(r'hash\s*=\s*([A-Fa-f0-9]*)', ini)
    hash_diff = set([])

    for h in ini_hashes:
        path = find_hash_path(h)
        if not path:
            # Hash not present anywhere in hashes dict
            print(f'\t\t{h}: | Unknown')
            continue

        if path.split('/')[3] == 'texture_hashes':
            character, version, part, _, index, texture_type = path.split('/')
            mini_path = '.'.join([part, index, texture_type])

            # Since object indexes can change from one version to the next, we can't
            # guarantee that, for example, the second texture assignment of version 1.3
            # corresponds to the same set of the textures as the second texture assignment
            # of version 2.0
            # Prediction: if at least one hash of a certain texture assignment matches with the next
            # version's, then those 2 texture assignments must correspond to the same textures
            # Thus, instead of immediately comparing the texure assignments of version 2.0 with that
            # of version of 1.3, I will gradually go through versions in between 1.3 and 2.0 and upgrade
            # the hash to maximize the likelihood of figuring out the matching texture at each step
            # since its very unlikely that all hashes changes between 2 consecutive versions for matching
            # texture assignments.

            current_to_target_index_map = find_matching_index_map(character, version, part, target_version)
            target_texture_hashes_index = current_to_target_index_map[index]
            target_texture_hashes = hashes[character][target_version][part]['texture_hashes'][target_texture_hashes_index]
            if texture_type in target_texture_hashes:
                target_hash = target_texture_hashes[texture_type]
                if h != target_hash:
                    print(f'\t\t{h}: - Mismatch\t{mini_path}')
                    hash_diff.add((h, target_hash))
                else:
                    print(f'\t\t{h}: + Match\t{mini_path}')
            else:
                print(f'\t\t{h}: | Unknown')

        else:
            character, version, part, attribute = path.split('/')
            mini_path = '.'.join([part, attribute])

            # Position_vb can have multiple hashes for hsr
            # Consider:
            #   1.6 Position Hashes = [d252d8ba, 7351b64a]
            #   2.0 Position Hashes = [d252d8ba, c1db0d65]
            # Pain...
            # The index of the hashes should always be consistent
            # [default, extra]
            # This way we can easily know that the hash
            #   changed from 7351b64a to c1db0d65
            #   and not from 7351b64a to d252d8ba
            # Problem: extra position hash may be required in a certain version
            # but no longer needed after an update (example: Hook)
            # Nevermind I hate this, FIXME later
            if len(hashes[character][version][part][attribute]) == len(hashes[character][target_version][part][attribute]):
                index = hashes[character][version][part][attribute].index(h)
                target_version_hash = hashes[character][target_version][part][attribute][index]
                if h != target_version_hash:
                    print(f'\t\t{h}: - Mismatch\t{mini_path}')
                    hash_diff.add((h, target_version_hash))
                else:
                    print(f'\t\t{h}: + Match\t{mini_path}')
            else:
                print(path)
                print('Something\'s wrong...')
                return set([])

    return hash_diff

def find_matching_index_map(character, version, part, target_version):

    current_version = version
    current_texture_hashes = hashes[character][current_version][part]['texture_hashes']
    indexes_map = {
        index:index
        for index in current_texture_hashes
    }

    for inbtwn_version in hashes[character]:
        if inbtwn_version <= version: continue
        if target_version < inbtwn_version: continue
        inbtwn_texture_hashes = hashes[character][inbtwn_version][part]['texture_hashes']

        inbtwn_indexes_map = get_matching_indexes(current_texture_hashes, inbtwn_texture_hashes)
        if not inbtwn_indexes_map:
            # Couldn't find matching indexes between 2 versions
            print('Couldn\'t find matching indexes between 2 versions')
            print(current_version, inbtwn_version)
            print(current_texture_hashes)
            print(inbtwn_texture_hashes)
            print(inbtwn_indexes_map)
            input('Failed')
            exit()
        else:
            # print(current_version, inbtwn_version)
            # print(current_texture_hashes)
            # print(inbtwn_texture_hashes)
            # print(inbtwn_indexes_map)
            # print()
            indexes_map = {
                i: inbtwn_indexes_map[indexes_map[i]]
                for i in indexes_map
            }
        

        current_version = inbtwn_version
        current_texture_hashes = inbtwn_texture_hashes

    return indexes_map


def get_matching_indexes(old_texture_hashes, new_texture_hashes):
    index_mapping = {}

    if list(old_texture_hashes.keys()) == list(new_texture_hashes.keys()):
        return {i:i for i in old_texture_hashes}

    for old_index in old_texture_hashes:
        index_mapping[old_index] = None
        old_partial_texture_hashes = old_texture_hashes[old_index]

        for new_index in new_texture_hashes:
            new_partial_texture_hashes = new_texture_hashes[new_index]
            if len(old_partial_texture_hashes) != len(new_partial_texture_hashes):
                continue

            common_texture_hashes = (
                set(old_partial_texture_hashes.values())
                .intersection(
                    set(new_partial_texture_hashes.values())
                )
            )
            if (
                len(common_texture_hashes) > 0
                and new_index not in index_mapping.values()
            ):
                index_mapping[old_index] = new_index
                break
        else:
            # Failed to find matching texture hashes for a certain index
            return None
    return index_mapping


# --------------------------------------------------------------------------------------------------------------- #
# --------------------------------------------------------------------------------------------------------------- #

# Not Optimal... ehhhhhhhhhh FIXME later
def get_title_of_section(section): return re.search(r'\[(.*)\]', section).group()[1:-1]
def get_section_by_title(ini, title):
    match = re.search(section_title_pattern(title), ini)
    return match, *match.span()
def remove_section_by_title(ini, title):
    _, i, j = get_section_by_title(ini, title)
    ini = ''.join([ini[:i-1], ini[j+1:]])
    print('\tRemoved ["{}"]'.format(title))
    return ini
def add_section_after_title(ini, title, new_section):
    _, _, j = get_section_by_title(ini, title)
    ini = ''.join([ini[:j+1], new_section, ini[j+1:]])
    print('\tAdded new section ["{}"] after ["{}"]'.format(get_title_of_section(new_section), title))
    return ini
def edit_title_of_section(ini, old_title, new_title):
    section, i, j = get_section_by_title(ini, old_title)
    section = section.group().replace(old_title, new_title)
    ini = ''.join([ini[:i], section, ini[j:]])
    print('\tChanged section title from ["{}"] to ["{}"]'.format(old_title, new_title))
    return ini
# --------------------------------------------------------------------------------------------------------------- #
# --------------------------------------------------------------------------------------------------------------- #

# Won't match the very last section
section_pattern = re.compile(
    pattern=r'''
        (
            \[(?P<title>.*)\]
            (?P<content>[\s\S]*?)
            (?=\s*(?:\s*;.*\n)*\s*\[)
        )
    ''',
    flags=re.VERBOSE
)

section_title_pattern = lambda title: re.compile(
    pattern=r'''
        (
            \[(?P<title>{})\]
            \s*hash\s*=\s*(?P<hash>[A-Fa-f0-9]*)\s*\n
            (\s*match_first_index\s*=\s*(?P<first_index>\d+)\s*\n)?
            (?P<rest>[\s\S]*?)
            (?=\s*(?:\s*;.*\n)*\s*\[)
        )
    '''.format(title),
    flags=re.VERBOSE
)
section_hash_pattern =  lambda hash: re.compile(
    pattern = r'''
        (
            \[(?P<title>.*)\]
            \s*hash\s*=\s*(?P<hash>{})\s*\n
            (\s*match_first_index\s*=\s*(?P<first_index>\d+)\s*\n)?
            (?P<rest>[\s\S]*?)
            (?=\s*(?:\s*;.*\n)*\s*\[)
        )
    '''.format(hash),
    flags=re.VERBOSE
)
section_hash_index_pattern =  lambda hash, first_index: re.compile(
    pattern = r'''
        (
            \[(?P<title>.*)\]
            \s*hash\s*=\s*(?P<hash>{})\s*\n
            \s*match_first_index\s*=\s*(?P<first_index>{})\s*\n
            (?P<rest>[\s\S]*?)
            (?=\s*(?:\s*;.*\n)*\s*\[)
        )
    '''.format(hash, first_index),
    flags=re.VERBOSE
)

# --------------------------------------------------------------------------------------------------------------- #
# --------------------------------------------------------------------------------------------------------------- #

flat_hashes = {}
hashes = {
    "Arlan": {
        "1.3": {
            "Hair": {"draw_vb": ["adce6688"], "position_vb": ["6aee5919"], "blend_vb": ["b9ac47a5"], "texcoord_vb": ["87e51b21"], "ib": ["801f0607"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "21c2354a", "LightMap": "1fdfbbdc"}}},
            "Head": {"draw_vb": ["0a432b82"], "position_vb": ["25060ff7"], "blend_vb": ["642d3ecb"], "texcoord_vb": ["201f3069"], "ib": ["2e4a2fcf"], "object_indexes": [0, 11004], "texture_hashes": {"0": {"Diffuse": "9a85af8a", "LightMap": "bb5905b2"}, "11004": {"Diffuse": "dd2d6fde", "LightMap": "bb5905b2"}}},
            "Body": {"draw_vb": ["8cc7a1d1"], "position_vb": ["3f301db1"], "blend_vb": ["9db0235e"], "texcoord_vb": ["2b98f3d1"], "ib": ["cb3a3965"], "object_indexes": [0, 23412, 42429], "texture_hashes": {"0": {"Diffuse": "52e4750b", "LightMap": "efc1554c"}, "23412": {"Diffuse": "d1e827e0", "LightMap": "b83d39c9"}, "42429": {"Diffuse": "d1e827e0"}}}
        },
        "1.6": {
            "Hair": {"draw_vb": ["adce6688"], "position_vb": ["6aee5919"], "blend_vb": ["b9ac47a5"], "texcoord_vb": ["87e51b21"], "ib": ["801f0607"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "21c2354a", "LightMap": "1fdfbbdc"}}},
            "Head": {"draw_vb": ["0a432b82"], "position_vb": ["25060ff7"], "blend_vb": ["642d3ecb"], "texcoord_vb": ["201f3069"], "ib": ["2e4a2fcf"], "object_indexes": [0, 11004], "texture_hashes": {"0": {"Diffuse": "9a85af8a", "LightMap": "bb5905b2"}, "11004": {"Diffuse": "dd2d6fde", "LightMap": "bb5905b2"}}},
            "Body": {"draw_vb": ["8cc7a1d1"], "position_vb": ["3f301db1"], "blend_vb": ["9db0235e"], "texcoord_vb": ["2b98f3d1"], "ib": ["cb3a3965"], "object_indexes": [0, 23412, 42429], "texture_hashes": {"0": {"Diffuse": "52e4750b", "LightMap": "49f0a509"}, "23412": {"Diffuse": "d1e827e0", "LightMap": "ffaf499a"}, "42429": {"Diffuse": "d1e827e0"}}}
        },
        "2.0": {
            "Hair": {"draw_vb": ["adce6688"], "position_vb": ["6aee5919"], "blend_vb": ["b9ac47a5"], "texcoord_vb": ["87e51b21"], "ib": ["801f0607"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "21c2354a", "LightMap": "1fdfbbdc"}}},
            "Head": {"draw_vb": ["0a432b82"], "position_vb": ["25060ff7"], "blend_vb": ["642d3ecb"], "texcoord_vb": ["201f3069"], "ib": ["2e4a2fcf"], "object_indexes": [0, 11004], "texture_hashes": {"0": {"Diffuse": "9a85af8a"}, "11004": {}}},
            "Body": {"draw_vb": ["8cc7a1d1"], "position_vb": ["3f301db1"], "blend_vb": ["aa7d97fd"], "texcoord_vb": ["40436908"], "ib": ["31ebfc6e"], "object_indexes": [0, 23412, 41721, 42429], "texture_hashes": {"0": {"Diffuse": "52e4750b", "LightMap": "49f0a509"}, "23412": {"Diffuse": "d1e827e0", "LightMap": "ffaf499a"}, "41721": {"Diffuse": "d1e827e0", "LightMap": "ffaf499a"}, "42429": {"Diffuse": "d1e827e0"}}}
        },
    },
    "Asta": {
        "1.3": {
            "Hair": {"draw_vb": ["cde8d751"], "position_vb": ["4e29dad2"], "blend_vb": ["ed4eea96"], "texcoord_vb": ["6406c03e"], "ib": ["84668635"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "9bd1710d", "LightMap": "8206809f"}}},
            "Head": {"draw_vb": ["618d1c95"], "position_vb": ["6f2e00c4"], "blend_vb": ["8fd302a3"], "texcoord_vb": ["9852cb10"], "ib": ["46b9e3dc"], "object_indexes": [0, 12699], "texture_hashes": {"0": {"Diffuse": "0fb34dc9", "LightMap": "bb5905b2"}, "12699": {"Diffuse": "4643efe8", "LightMap": "bb5905b2"}}},
            "Body": {"draw_vb": ["0b10db89"], "position_vb": ["b8e767e9"], "blend_vb": ["1959dff4"], "texcoord_vb": ["46c9c299"], "ib": ["099dd85b"], "object_indexes": [0, 40161, 49917], "texture_hashes": {"0": {"Diffuse": "fb0f55f4", "LightMap": "478a60ec"}, "40161": {"Diffuse": "3cc949c8", "LightMap": "71c42c40"}, "49917": {"Diffuse": "3cc949c8"}}}
        },
        "1.6": {
            "Hair": {"draw_vb": ["cde8d751"], "position_vb": ["4e29dad2"], "blend_vb": ["ed4eea96"], "texcoord_vb": ["6406c03e"], "ib": ["84668635"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "9bd1710d", "LightMap": "8206809f"}}},
            "Head": {"draw_vb": ["618d1c95"], "position_vb": ["6f2e00c4"], "blend_vb": ["8fd302a3"], "texcoord_vb": ["9852cb10"], "ib": ["46b9e3dc"], "object_indexes": [0, 12699], "texture_hashes": {"0": {"Diffuse": "0fb34dc9", "LightMap": "bb5905b2"}, "12699": {"Diffuse": "4643efe8", "LightMap": "bb5905b2"}}},
            "Body": {"draw_vb": ["0b10db89"], "position_vb": ["b8e767e9"], "blend_vb": ["1959dff4"], "texcoord_vb": ["46c9c299"], "ib": ["099dd85b"], "object_indexes": [0, 40161, 49917], "texture_hashes": {"0": {"Diffuse": "fb0f55f4", "LightMap": "088765db"}, "40161": {"Diffuse": "3cc949c8", "LightMap": "701d9092"}, "49917": {"Diffuse": "fb0f55f4"}}}
        },
        "2.0": {
            "Hair": {"draw_vb": ["cde8d751"], "position_vb": ["4e29dad2"], "blend_vb": ["ed4eea96"], "texcoord_vb": ["6406c03e"], "ib": ["84668635"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "9bd1710d", "LightMap": "8206809f"}}},
            "Head": {"draw_vb": ["618d1c95"], "position_vb": ["6f2e00c4"], "blend_vb": ["8fd302a3"], "texcoord_vb": ["9852cb10"], "ib": ["46b9e3dc"], "object_indexes": [0, 12699], "texture_hashes": {"0": {"Diffuse": "0fb34dc9"}, "12699": {}}},
            "Body": {"draw_vb": ["0b10db89"], "position_vb": ["b8e767e9"], "blend_vb": ["f65d0287"], "texcoord_vb": ["337e94ce"], "ib": ["8fb66ce1"], "object_indexes": [0, 4791, 11823, 12510, 47880], "texture_hashes": {"0": {"Diffuse": "fb0f55f4", "LightMap": "088765db"}, "4791": {"Diffuse": "3cc949c8", "LightMap": "701d9092"}, "11823": {"Diffuse": "fb0f55f4"}, "12510": {"Diffuse": "fb0f55f4", "LightMap": "701d9092"}, "47880": {"Diffuse": "3cc949c8", "LightMap": "701d9092"}}}
        }
    },
    "Bailu": {
        "1.6": {
            "Hair": {"draw_vb": ["a85facf8"], "position_vb": ["1779da3f"], "blend_vb": ["68cef846"], "texcoord_vb": ["4387779e"], "ib": ["624e3c31"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "d1df61ab", "LightMap": "dfe514d8"}}},
            "Head": {"draw_vb": ["cbf2493c"], "position_vb": ["0ae19e5d"], "blend_vb": ["15a034fc"], "texcoord_vb": ["5b2d5cf9"], "ib": ["effe7d6d"], "object_indexes": [0, 14466], "texture_hashes": {"0": {"Diffuse": "52a50074", "LightMap": "bb5905b2"}, "14466": {"Diffuse": "46bc1883", "LightMap": "bb5905b2"}}},
            "Body": {"draw_vb": ["ee0d45fe"], "position_vb": ["5dfaf99e", "7053ca2b"], "blend_vb": ["9a3fcfb7"], "texcoord_vb": ["e5417fe2"], "ib": ["dbf90364"], "object_indexes": [0, 36429], "texture_hashes": {"0": {"Diffuse": "e3ea3823", "LightMap": "74d8fa7a"}, "36429": {"Diffuse": "de6e235f", "LightMap": "bdab2370"}}}
        },
        "2.0": {
            "Hair": {"draw_vb": ["a85facf8"], "position_vb": ["1779da3f"], "blend_vb": ["68cef846"], "texcoord_vb": ["4387779e"], "ib": ["624e3c31"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "d1df61ab", "LightMap": "dfe514d8"}}},
            "Head": {"draw_vb": ["cbf2493c"], "position_vb": ["0ae19e5d"], "blend_vb": ["15a034fc"], "texcoord_vb": ["5b2d5cf9"], "ib": ["effe7d6d"], "object_indexes": [0, 14466], "texture_hashes": {"0": {"Diffuse": "52a50074"}, "14466": {}}},
            "Body": {"draw_vb": ["ee0d45fe"], "position_vb": ["5dfaf99e", "e2fb7ce0"], "blend_vb": ["96a4a724"], "texcoord_vb": ["d7a8228a"], "ib": ["680253f0"], "object_indexes": [0, 33984, 56496, 62601], "texture_hashes": {"0": {"Diffuse": "e3ea3823", "LightMap": "74d8fa7a"}, "33984": {"Diffuse": "de6e235f", "LightMap": "bdab2370"}, "56496": {"Diffuse": "de6e235f", "LightMap": "bdab2370"}, "62601": {"Diffuse": "e3ea3823", "LightMap": "74d8fa7a"}}}
        }
    },
    "Blade": {
        "1.3": {
            "Hair": {"draw_vb": ["419db05a"], "position_vb": ["71b698d8"], "blend_vb": ["260391f8"], "texcoord_vb": ["ff18d193"], "ib": ["60d6a2c4"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "7e354cb4", "LightMap": "32919d62"}}},
            "Head": {"draw_vb": ["485280e8"], "position_vb": ["90237dd2"], "blend_vb": ["2bc042b8"], "texcoord_vb": ["ccc8676c"], "ib": ["b2aa2b13"], "object_indexes": [0, 13026], "texture_hashes": {"0": {"Diffuse": "7976e48f", "LightMap": "bb5905b2"}, "13026": {"Diffuse": "7976e48f", "LightMap": "bb5905b2"}}},
            "Body": {"draw_vb": ["553ae2f8"], "position_vb": ["e6cd5e98"], "blend_vb": ["4bb44b35"], "texcoord_vb": ["b931dfc7"], "ib": ["5d03ae61"], "object_indexes": [0, 35790], "texture_hashes": {"0": {"Diffuse": "1082d394", "LightMap": "b95b80ad"}, "35790": {"Diffuse": "409cd5c1", "LightMap": "0b7675c2"}}}
        },
        "1.6": {
            "Hair": {"draw_vb": ["419db05a"], "position_vb": ["71b698d8"], "blend_vb": ["260391f8"], "texcoord_vb": ["ff18d193"], "ib": ["60d6a2c4"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "7e354cb4", "LightMap": "32919d62"}}},
            "Head": {"draw_vb": ["485280e8"], "position_vb": ["90237dd2"], "blend_vb": ["2bc042b8"], "texcoord_vb": ["ccc8676c"], "ib": ["b2aa2b13"], "object_indexes": [0, 13026], "texture_hashes": {"0": {"Diffuse": "7976e48f", "LightMap": "bb5905b2"}, "13026": {"Diffuse": "7976e48f", "LightMap": "bb5905b2"}}},
            "Body": {"draw_vb": ["553ae2f8"], "position_vb": ["e6cd5e98"], "blend_vb": ["4bb44b35"], "texcoord_vb": ["b931dfc7"], "ib": ["5d03ae61"], "object_indexes": [0, 35790], "texture_hashes": {"0": {"Diffuse": "1082d394", "LightMap": "459ea4f3"}, "35790": {"Diffuse": "409cd5c1", "LightMap": "bdbde74c"}}}
        },
        "2.0": {
            "Hair": {"draw_vb": ["419db05a"], "position_vb": ["71b698d8"], "blend_vb": ["260391f8"], "texcoord_vb": ["ff18d193"], "ib": ["60d6a2c4"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "7e354cb4", "LightMap": "32919d62"}}},
            "Head": {"draw_vb": ["485280e8"], "position_vb": ["9bc595ba"], "blend_vb": ["2bc042b8"], "texcoord_vb": ["ccc8676c"], "ib": ["b2aa2b13"], "object_indexes": [0, 13026], "texture_hashes": {"0": {"Diffuse": "6fa7fbdc"}, "13026": {}}},
            "Body": {"draw_vb": ["553ae2f8"], "position_vb": ["e6cd5e98"], "blend_vb": ["4cc66b74"], "texcoord_vb": ["f7896b3e"], "ib": ["0eb1e389"], "object_indexes": [0, 35790, 44814], "texture_hashes": {"0": {"Diffuse": "1082d394", "LightMap": "459ea4f3"}, "35790": {"Diffuse": "409cd5c1", "LightMap": "bdbde74c"}, "44814": {"Diffuse": "409cd5c1", "LightMap": "bdbde74c"}}}
        }
    },
    "Bronya": {
        "1.3": {
            "Hair": {"draw_vb": ["7f5e24df"], "position_vb": ["8123eaff"], "blend_vb": ["a5ba7ead"], "texcoord_vb": ["d6153000"], "ib": ["70fd4690"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "79319861", "LightMap": "c476c030"}}},
            "Head": {"draw_vb": ["204acd53"], "position_vb": ["9718281f"], "blend_vb": ["314fb3a3"], "texcoord_vb": ["de9ba119"], "ib": ["a9ffadaf"], "object_indexes": [0, 11274], "texture_hashes": {"0": {"Diffuse": "901262ce", "LightMap": "bb5905b2"}, "11274": {"Diffuse": "4643efe8", "LightMap": "bb5905b2"}}},
            "Body": {"draw_vb": ["aa790868"], "position_vb": ["198eb408", "3dddc093"], "blend_vb": ["42a7de3a"], "texcoord_vb": ["39d9a850"], "ib": ["1d057d1a"], "object_indexes": [0, 36345], "texture_hashes": {"0": {"Diffuse": "0b49e488", "LightMap": "f25b360a",  "StockingMap": "ac738042"}, "36345": {"Diffuse": "e1c9d15e", "LightMap": "6989bd40", "StockingMap": "720783d5"}}}
        },
        "1.6": {
            "Hair": {"draw_vb": ["7f5e24df"], "position_vb": ["8123eaff"], "blend_vb": ["a5ba7ead"], "texcoord_vb": ["d6153000"], "ib": ["70fd4690"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "79319861", "LightMap": "c476c030"}}},
            "Head": {"draw_vb": ["204acd53"], "position_vb": ["9718281f"], "blend_vb": ["314fb3a3"], "texcoord_vb": ["de9ba119"], "ib": ["a9ffadaf"], "object_indexes": [0, 11274], "texture_hashes": {"0": {"Diffuse": "901262ce", "LightMap": "bb5905b2"}, "11274": {"Diffuse": "4643efe8", "LightMap": "bb5905b2"}}},
            "Body": {"draw_vb": ["aa790868"], "position_vb": ["198eb408", "3dddc093"], "blend_vb": ["42a7de3a"], "texcoord_vb": ["39d9a850"], "ib": ["1d057d1a"], "object_indexes": [0, 36345], "texture_hashes": {"0": {"Diffuse": "0b49e488", "LightMap": "066f1a5a",  "StockingMap": "ac738042"}, "36345": {"Diffuse": "e1c9d15e", "LightMap": "5161422e", "StockingMap": "720783d5"}}}
        },
        "2.0": {
            "Hair": {"draw_vb": ["4e327afb"], "position_vb": ["4265a087"], "blend_vb": ["cd417d46"], "texcoord_vb": ["2ec44855"], "ib": ["2d03d71b"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "79319861", "LightMap": "c476c030"}}},
            "Head": {"draw_vb": ["204acd53"], "position_vb": ["9718281f"], "blend_vb": ["314fb3a3"], "texcoord_vb": ["de9ba119"], "ib": ["a9ffadaf"], "object_indexes": [0, 11274], "texture_hashes": {"0": {"Diffuse": "901262ce"}, "11274": {}}},
            "Body": {"draw_vb": ["aa790868"], "position_vb": ["198eb408", "08f2d6dd"], "blend_vb": ["09c90e7f"], "texcoord_vb": ["0d67a9c3"], "ib": ["29d03f40"], "object_indexes": [0, 34431, 36345, 60423], "texture_hashes": {"0": {"Diffuse": "0b49e488", "LightMap": "066f1a5a", "StockingMap": "ac738042"}, "34431": {"Diffuse": "0b49e488", "LightMap": "066f1a5a"}, "36345": {"Diffuse": "e1c9d15e", "LightMap": "5161422e", "StockingMap": "720783d5"}, "60423": {"Diffuse": "e1c9d15e", "LightMap": "5161422e"}}}
        }
    },
    "Clara": {
        "1.6": {
            "Hair": {"draw_vb": ["7365de7c"], "position_vb": ["8c56882c"], "blend_vb": ["397056c0"], "texcoord_vb": ["572f5b77"], "ib": ["58982bbd"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "4c5e718d", "LightMap": "7fe8d517"}}},
            "Head": {"draw_vb": ["c1db0d65"], "position_vb": ["d252d8ba"], "blend_vb": ["01c3ad70"], "texcoord_vb": ["7351b64a"], "ib": ["3d36602a"], "object_indexes": [0, 11760], "texture_hashes": {"0": {"Diffuse": "b6ba0179", "LightMap": "bb5905b2"}, "11760": {"Diffuse": "2da564b0", "LightMap": "bb5905b2"}}},
            "Body": {"draw_vb": ["da981c17"], "position_vb": ["696fa077"], "blend_vb": ["375272cb"], "texcoord_vb": ["5dfa8761"], "ib": ["f92afebc"], "object_indexes": [0, 19293], "texture_hashes": {"0": {"Diffuse": "af43bb7c", "LightMap": "ffd2f41b"}, "19293": {"Diffuse": "ff7a7e5e", "LightMap": "6c866716"}}}
        },
        "2.0": {
            "Hair": {"draw_vb": ["bcfb045b"], "position_vb": ["486f6900"], "blend_vb": ["d7130c52"], "texcoord_vb": ["08caadac"], "ib": ["338bbeec"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "4c5e718d", "LightMap": "7fe8d517"}}},
            "Head": {"draw_vb": ["c1db0d65"], "position_vb": ["d252d8ba"], "blend_vb": ["01c3ad70"], "texcoord_vb": ["7351b64a"], "ib": ["3d36602a"], "object_indexes": [0, 11760], "texture_hashes": {"0": {"Diffuse": "b6ba0179"}, "11760": {}}},
            "Body": {"draw_vb": ["8c9c698e"], "position_vb": ["3f6bd5ee"], "blend_vb": ["89e485a2"], "texcoord_vb": ["a444344c"], "ib": ["4a58be98"], "object_indexes": [0, 2016, 19290, 50910], "texture_hashes": {"0": {"Diffuse": "af43bb7c", "LightMap": "ffd2f41b"}, "2016": {"Diffuse": "af43bb7c", "LightMap": "ffd2f41b"}, "19290": {"Diffuse": "ff7a7e5e", "LightMap": "6c866716"}, "50910": {"Diffuse": "ff7a7e5e", "LightMap": "6c866716"}}}
        }
    },
    "DanHeng": {
        "1.6": {
            "Hair": {"draw_vb": ["acf975aa"], "position_vb": ["b591da57"], "blend_vb": ["031da129"], "texcoord_vb": ["cc05d7f3"], "ib": ["5d61b5b0"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "02394eab", "LightMap": "98fd88ae"}}},
            "Head": {"draw_vb": ["cf9c7841"], "position_vb": ["8ed66c8a"], "blend_vb": ["5bfc6e67"], "texcoord_vb": ["f01e58df"], "ib": ["a547f1ac"], "object_indexes": [0, 13443], "texture_hashes": {"0": {"Diffuse": "1e764817", "LightMap": "bb5905b2"}, "13443": {"Diffuse": "fd91fe9f", "LightMap": "bb5905b2"}}},
            "Body": {"draw_vb": ["2c5a53ab"], "position_vb": ["9fadefcb"], "blend_vb": ["814e4894"], "texcoord_vb": ["ab30fd81"], "ib": ["be813760"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "f256d83c", "LightMap": "5e3149d6"}}}
        },
        "2.0": {
            "Hair": {"draw_vb": ["acf975aa"], "position_vb": ["b591da57"], "blend_vb": ["031da129"], "texcoord_vb": ["cc05d7f3"], "ib": ["5d61b5b0"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "02394eab", "LightMap": "98fd88ae"}}},
            "Head": {"draw_vb": ["cf9c7841"], "position_vb": ["8ed66c8a"], "blend_vb": ["5bfc6e67"], "texcoord_vb": ["0c5e8d34"], "ib": ["a547f1ac"], "object_indexes": [0, 13443], "texture_hashes": {"0": {"Diffuse": "1e764817"}, "13443": {}}},
            "Body": {"draw_vb": ["2c5a53ab"], "position_vb": ["9fadefcb"], "blend_vb": ["b7594abd"], "texcoord_vb": ["8bdfb25d"], "ib": ["457b4223"], "object_indexes": [0, 49005], "texture_hashes": {"0": {"Diffuse": "95212661", "LightMap": "5e3149d6"}, "49005": {"Diffuse": "95212661", "LightMap": "5e3149d6"}}}
        }
    },
    "DanHengIL": {
        "1.6": {
            "Hair": {"draw_vb": ["2f69b239"], "position_vb": ["09d4edc5"], "blend_vb": ["94158e74"], "texcoord_vb": ["560cb389"], "ib": ["8b476756"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "5f6f803e", "LightMap": "ec8baa47"}}},
            "Head": {"draw_vb": ["e556ac29"], "position_vb": ["c7751dba"], "blend_vb": ["81a1d223"], "texcoord_vb": ["3748c306"], "ib": ["01d6bb55"], "object_indexes": [0, 13350], "texture_hashes": {"0": {"Diffuse": "d64ab9dc", "LightMap": "bb5905b2"}, "13350": {"Diffuse": "fd91fe9f", "LightMap": "bb5905b2"}}},
            "Body": {"draw_vb": ["dc21ac4d"], "position_vb": ["6fd6102d"], "blend_vb": ["211b0f44"], "texcoord_vb": ["0ffb8233"], "ib": ["1a7ee87c"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "85486705", "LightMap": "ef65d29c"}}}
        },
        "2.0": {
            "Hair": {"draw_vb": ["2f69b239"], "position_vb": ["09d4edc5"], "blend_vb": ["94158e74"], "texcoord_vb": ["560cb389"], "ib": ["8b476756"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "5f6f803e", "LightMap": "ec8baa47"}}},
            "Head": {"draw_vb": ["e556ac29"], "position_vb": ["c7751dba"], "blend_vb": ["81a1d223"], "texcoord_vb": ["3748c306"], "ib": ["01d6bb55"], "object_indexes": [0, 13350], "texture_hashes": {"0": {"Diffuse": "d64ab9dc"}, "13350": {}}},
            "Body": {"draw_vb": ["dc21ac4d"], "position_vb": ["6fd6102d"], "blend_vb": ["9cbdcefd"], "texcoord_vb": ["0f8da6ba"], "ib": ["7cb75a5e"], "object_indexes": [0, 47133], "texture_hashes": {"0": {"Diffuse": "85486705", "LightMap": "ef65d29c"}, "47133": {"Diffuse": "85486705", "LightMap": "ef65d29c"}}}
        }
    },
    "DrRatio": {
        "1.6": {
            "Hair": {"draw_vb": ["d1795906"], "position_vb": ["4d6e85c4"], "blend_vb": ["ecc545c0"], "texcoord_vb": ["a8c25bde"], "ib": ["f205cf29"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "013f4f5d", "LightMap": "8eccb31c"}}},
            "Head": {"draw_vb": ["70238f05"], "position_vb": ["8dfb8014"], "blend_vb": ["e5d73fe3"], "texcoord_vb": ["874d30a8"], "ib": ["ad2be93d"], "object_indexes": [0, 12354], "texture_hashes": {"0": {"Diffuse": "29a331d7"}, "12354": {}}},
            "Body": {"draw_vb": ["dc2c9035"], "position_vb": ["6fdb2c55"], "blend_vb": ["14c2ea53"], "texcoord_vb": ["32ccb687"], "ib": ["4a12ec28"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "d8ae56ba", "LightMap": "9fa75d99"}}}
        },
        "2.0": {
            "Hair": {"draw_vb": ["fbcffe5a"], "position_vb": ["5ca10450"], "blend_vb": ["03b5a3cf"], "texcoord_vb": ["26a8f257"], "ib": ["76d7d3f3"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "013f4f5d", "LightMap": "8eccb31c"}}},
            "Head": {"draw_vb": ["9857f892"], "position_vb": ["b88dc8c6"], "blend_vb": ["6e1dc670"], "texcoord_vb": ["91f740da"], "ib": ["82bc4a2d"], "object_indexes": [0, 12354], "texture_hashes": {"0": {"Diffuse": "29a331d7"}, "12354": {}}},
            "Body": {"draw_vb": ["d5f71e0e"], "position_vb": ["6600a26e"], "blend_vb": ["ec519551"], "texcoord_vb": ["e6b81399"], "ib": ["37c47042"], "object_indexes": [0, 56361], "texture_hashes": {"0": {"Diffuse": "d8ae56ba", "LightMap": "9fa75d99"}, "56361": {"Diffuse": "d8ae56ba", "LightMap": "9fa75d99"}}}
        }
    },
    "FuXuan": {
        "1.6": {
            "Hair": {"draw_vb": ["84ba05f1"], "position_vb": ["5f23a159"], "blend_vb": ["8f1c057c"], "texcoord_vb": ["73b1fe83"], "ib": ["a628f540"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "df067d4d", "LightMap": "dfc8fb64"}}},
            "Head": {"draw_vb": ["eb684772"], "position_vb": ["f8d8d92e"], "blend_vb": ["b11ec441"], "texcoord_vb": ["a763034a"], "ib": ["e6bdf122"], "object_indexes": [0, 12246], "texture_hashes": {"0": {"Diffuse": "0dd26508", "LightMap": "bb5905b2"}, "12246": {"Diffuse": "2da564b0", "LightMap": "bb5905b2"}}},
            "Body": {"draw_vb": ["529a3934"], "position_vb": ["e16d8554"], "blend_vb": ["db04943c"], "texcoord_vb": ["71906b4e"], "ib": ["7d77bdb5"], "object_indexes": [0, 46797], "texture_hashes": {"0": {"Diffuse": "9e822610", "LightMap": "50b30274"}, "46797": {"Diffuse": "0172c74d", "LightMap": "d9171ad6", "StockingMap": "02291372"}}}
        },
        "2.0": {
            "Hair": {"draw_vb": ["84ba05f1"], "position_vb": ["5f23a159"], "blend_vb": ["8f1c057c"], "texcoord_vb": ["73b1fe83"], "ib": ["a628f540"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "df067d4d", "LightMap": "dfc8fb64"}}},
            "Head": {"draw_vb": ["eb684772"], "position_vb": ["f8d8d92e"], "blend_vb": ["b11ec441"], "texcoord_vb": ["a763034a"], "ib": ["e6bdf122"], "object_indexes": [0, 12246], "texture_hashes": {"0": {"Diffuse": "0dd26508"}, "12246": {}}},
            "Body": {"draw_vb": ["529a3934"], "position_vb": ["e16d8554"], "blend_vb": ["3f5bd667"], "texcoord_vb": ["45b0663d"], "ib": ["c230f24a"], "object_indexes": [0, 39018, 57636, 65415], "texture_hashes": {"0": {"Diffuse": "9e822610", "LightMap": "50b30274"}, "39018": {"Diffuse": "0172c74d", "LightMap": "d9171ad6", "StockingMap": "02291372"}, "57636": {"Diffuse": "9e822610", "LightMap": "50b30274"}, "65415": {"Diffuse": "0172c74d", "LightMap": "d9171ad6", "StockingMap": "02291372"}}}
        }
    },
    "Gepard": {
        "1.6": {
            "Hair": {"draw_vb": ["0c9c901c"], "position_vb": ["26734c62"], "blend_vb": ["ff3a4705"], "texcoord_vb": ["0485f702"], "ib": ["39a97d9e"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "71ba118e", "LightMap": "12718dd9"}}},
            "Head": {"draw_vb": ["417405f0"], "position_vb": ["19c9ccc9"], "blend_vb": ["37f39435"], "texcoord_vb": ["08b089e7"], "ib": ["a7f9383f"], "object_indexes": [0, 12579], "texture_hashes": {"0": {"Diffuse": "67bf8ce8", "LightMap": "bb5905b2"}, "12579": {"Diffuse": "7976e48f", "LightMap": "bb5905b2"}}},
            "Body": {"draw_vb": ["64e03e8e"], "position_vb": ["d71782ee"], "blend_vb": ["78fc31c0"], "texcoord_vb": ["d62bbd0f"], "ib": ["30aa99d6"], "object_indexes": [0, 31266], "texture_hashes": {"0": {"Diffuse": "19731fb9", "LightMap": "da172387"}, "31266": {"Diffuse": "369fb8ef", "LightMap": "2482636f"}}}
        },
        "2.0": {
            "Hair": {"draw_vb": ["0c9c901c"], "position_vb": ["26734c62"], "blend_vb": ["ff3a4705"], "texcoord_vb": ["0485f702"], "ib": ["39a97d9e"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "71ba118e", "LightMap": "12718dd9"}}},
            "Head": {"draw_vb": ["417405f0"], "position_vb": ["19c9ccc9"], "blend_vb": ["37f39435"], "texcoord_vb": ["08b089e7"], "ib": ["a7f9383f"], "object_indexes": [0, 12579], "texture_hashes": {"0": {"Diffuse": "67bf8ce8"}, "12579": {}}},
            "Body": {"draw_vb": ["64e03e8e"], "position_vb": ["d71782ee"], "blend_vb": ["9875df96"], "texcoord_vb": ["04094d7e"], "ib": ["1e4f876c"], "object_indexes": [0, 27621, 55773, 57774], "texture_hashes": {"0": {"Diffuse": "19731fb9", "LightMap": "da172387"}, "27621": {"Diffuse": "369fb8ef", "LightMap": "2482636f"}, "55773": {"Diffuse": "369fb8ef", "LightMap": "2482636f"}, "57774": {"Diffuse": "19731fb9", "LightMap": "da172387"}}}
        }
    },
    "Guinaifen": {
        "1.6": {
            "Hair": {"draw_vb": ["f405349a"], "position_vb": ["1b4cc6bb"], "blend_vb": ["7e75c06e"], "texcoord_vb": ["13df5773"], "ib": ["00fdde39"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "c88f1557", "LightMap": "33043521"}}},
            "Head": {"draw_vb": ["b853ead4"], "position_vb": ["735df382"], "blend_vb": ["3753bbee"], "texcoord_vb": ["ca672e2c"], "ib": ["9bee73d8"], "object_indexes": [0, 11928], "texture_hashes": {"0": {"Diffuse": "7c097e20", "LightMap": "bb5905b2"}, "11928": {"Diffuse": "4643efe8", "LightMap": "bb5905b2"}}},
            "Body": {"draw_vb": ["de1f98c0"], "position_vb": ["6de824a0", "4b1cdcfc"], "blend_vb": ["5b45f62b"], "texcoord_vb": ["6e216a03"], "ib": ["75d5ec54"], "object_indexes": [0, 34146], "texture_hashes": {"0": {"Diffuse": "e73b9426", "LightMap": "d6a8cff9", "StockingMap": "47551426"}, "34146": {"Diffuse": "d5d770b0", "LightMap": "a72e61d5"}}}
        },
        "2.0": {
            "Hair": {"draw_vb": ["f405349a"], "position_vb": ["1b4cc6bb"], "blend_vb": ["7e75c06e"], "texcoord_vb": ["13df5773"], "ib": ["00fdde39"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "c88f1557", "LightMap": "33043521"}}},
            "Head": {"draw_vb": ["b853ead4"], "position_vb": ["735df382"], "blend_vb": ["3753bbee"], "texcoord_vb": ["ca672e2c"], "ib": ["9bee73d8"], "object_indexes": [0, 11928], "texture_hashes": {"0": {"Diffuse": "7c097e20"}, "11928": {}}},
            "Body": {"draw_vb": ["637ad2db"], "position_vb": ["d08d6ebb", "506edd10"], "blend_vb": ["93f9c6fc"], "texcoord_vb": ["2eeff76f"], "ib": ["79900144"], "object_indexes": [0, 8907, 34146, 54723], "texture_hashes": {"0": {"Diffuse": "e73b9426", "LightMap": "d6a8cff9", "StockingMap": "47551426"}, "8907": {"Diffuse": "e73b9426", "LightMap": "d6a8cff9", "StockingMap": "47551426"}, "34146": {"Diffuse": "d5d770b0", "LightMap": "a72e61d5"}, "54723": {"Diffuse": "d5d770b0", "LightMap": "a72e61d5"}}}
        }
    },
    "Hanya": {
        "1.6": {
            "Body": {"draw_vb": ["ceff860d"], "position_vb": ["7d083a6d"], "blend_vb": ["4176e48c"], "texcoord_vb": ["a73510da"], "ib": ["42de1256"], "object_indexes": [0, 29886], "texture_hashes": {"0": {"Diffuse": "b6dea863", "LightMap": "b4d0253c", "StockingMap": "9233c696"}, "29886": {"Diffuse": "e7afec9f", "LightMap": "c2817103", "StockingMap": "ca76ff40"}}},
            "Head": {"draw_vb": ["ae996433"], "position_vb": ["adf8b2de"], "blend_vb": ["5311cf0a"], "texcoord_vb": ["83887f2a"], "ib": ["75fca075"], "object_indexes": [0, 11250], "texture_hashes": {"0": {"Diffuse": "19cae91f"}, "11250": {}}},
            "Hair": {"draw_vb": ["c6421b31"], "position_vb": ["10952bd7"], "blend_vb": ["a15c444f"], "texcoord_vb": ["197565f8"], "ib": ["bb38993a"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "8bc1d1db", "LightMap": "18503e31"}}}
        },
        "2.0": {
            "Hair": {"draw_vb": ["c6421b31"], "position_vb": ["10952bd7"], "blend_vb": ["a15c444f"], "texcoord_vb": ["197565f8"], "ib": ["bb38993a"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "8bc1d1db", "LightMap": "18503e31"}}},
            "Head": {"draw_vb": ["ae996433"], "position_vb": ["adf8b2de"], "blend_vb": ["5311cf0a"], "texcoord_vb": ["83887f2a"], "ib": ["75fca075"], "object_indexes": [0, 11250], "texture_hashes": {"0": {"Diffuse": "19cae91f"}, "11250": {}}},
            "Body": {"draw_vb": ["ceff860d"], "position_vb": ["7d083a6d"], "blend_vb": ["208022e7"], "texcoord_vb": ["69a81bdb"], "ib": ["b1c2c937"], "object_indexes": [0, 28818, 51666, 52734], "texture_hashes": {"0": {"Diffuse": "b6dea863", "LightMap": "b4d0253c", "StockingMap": "9233c696"}, "28818": {"Diffuse": "e7afec9f", "LightMap": "c2817103", "StockingMap": "ca76ff40"}, "51666": {"Diffuse": "b6dea863", "LightMap": "b4d0253c", "StockingMap": "9233c696"}, "52734": {"Diffuse": "e7afec9f", "LightMap": "c2817103", "StockingMap": "ca76ff40"}}}
        }
    },
    "Herta": {
        "1.6": {
            "Hair": {"draw_vb": ["f9eda56d"], "position_vb": ["2d748a84"], "blend_vb": ["40ff8968"], "texcoord_vb": ["d30fc7cc"], "ib": ["5ed4d217"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "d53e94bd", "LightMap": "84c9c04b"}}},
            "Head": {"draw_vb": ["011f3657"], "position_vb": ["93d98b8b"], "blend_vb": ["c1948160"], "texcoord_vb": ["8794f692"], "ib": ["d27ce7f6"], "object_indexes": [0, 12336], "texture_hashes": {"0": {"Diffuse": "029aeabf", "LightMap": "bb5905b2"}, "12336": {"Diffuse": "2da564b0", "LightMap": "bb5905b2"}}},
            "Body": {"draw_vb": ["93835e8f"], "position_vb": ["2074e2ef"], "blend_vb": ["74e01105"], "texcoord_vb": ["c12363b4"], "ib": ["5186a9b8"], "object_indexes": [0, 52458], "texture_hashes": {"0": {"Diffuse": "01057b08", "LightMap": "22d89ecd"}, "52458": {"Diffuse": "01057b08", "LightMap": "22d89ecd"}}}
        },
        "2.0": {
            "Hair": {"draw_vb": ["f9eda56d"], "position_vb": ["2d748a84"], "blend_vb": ["40ff8968"], "texcoord_vb": ["d30fc7cc"], "ib": ["5ed4d217"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "d53e94bd", "LightMap": "84c9c04b"}}},
            "Head": {"draw_vb": ["011f3657"], "position_vb": ["93d98b8b"], "blend_vb": ["c1948160"], "texcoord_vb": ["8794f692"], "ib": ["d27ce7f6"], "object_indexes": [0, 12336], "texture_hashes": {"0": {"Diffuse": "029aeabf"}, "12336": {}}},
            "Body": {"draw_vb": ["c08327f8"], "position_vb": ["73749b98"], "blend_vb": ["383d8083"], "texcoord_vb": ["91c0cb8e"], "ib": ["9553ff35"], "object_indexes": [0, 8814, 53166], "texture_hashes": {"0": {"Diffuse": "01057b08", "LightMap": "22d89ecd"}, "8814": {"Diffuse": "01057b08", "LightMap": "22d89ecd"}, "53166": {"Diffuse": "01057b08", "LightMap": "22d89ecd"}}}
        }
    },
    "Himeko": {
        "1.6": {
            "Hair": {"draw_vb": ["7c1e9348"], "position_vb": ["a8f00e3a"], "blend_vb": ["71a1c8eb"], "texcoord_vb": ["c08f4727"], "ib": ["c0127457"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "fc068361", "LightMap": "9adcae2d"}}},
            "Head": {"draw_vb": ["3f65f415"], "position_vb": ["9ca6e275"], "blend_vb": ["88093f50"], "texcoord_vb": ["e7c21ccd"], "ib": ["069eaf2d"], "object_indexes": [0, 11778], "texture_hashes": {"0": {"Diffuse": "1acfc83f", "LightMap": "bb5905b2"}, "11778": {"Diffuse": "ed4ddd3c", "LightMap": "bb5905b2"}}},
            "Body": {"draw_vb": ["f4b0bd6d"], "position_vb": ["4747010d", "5d98de11"], "blend_vb": ["d410e4b4"], "texcoord_vb": ["77cb214c"], "ib": ["e4640c8c"], "object_indexes": [0, 37002], "texture_hashes": {"0": {"Diffuse": "e2f15a68", "LightMap": "27bf0a6a"}, "37002": {"Diffuse": "24e4c5ad", "LightMap": "ce965b0d"}}}
        },
        "2.0": {
            "Hair": {"draw_vb": ["7c1e9348"], "position_vb": ["a8f00e3a"], "blend_vb": ["71a1c8eb"], "texcoord_vb": ["c08f4727"], "ib": ["c0127457"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "fc068361", "LightMap": "9adcae2d"}}},
            "Head": {"draw_vb": ["3f65f415"], "position_vb": ["9ca6e275"], "blend_vb": ["88093f50"], "texcoord_vb": ["e7c21ccd"], "ib": ["069eaf2d"], "object_indexes": [0, 11778], "texture_hashes": {"0": {"Diffuse": "1acfc83f"}, "11778": {}}},
            "Body": {"draw_vb": ["f4b0bd6d"], "position_vb": ["4747010d", "3cfb3645"], "blend_vb": ["16008525"], "texcoord_vb": ["b9e9ae3b"], "ib": ["e79e4018"], "object_indexes": [0, 27381, 37002, 47634], "texture_hashes": {"0": {"Diffuse": "e2f15a68", "LightMap": "27bf0a6a"}, "27381": {"Diffuse": "e2f15a68", "LightMap": "27bf0a6a"}, "37002": {"Diffuse": "24e4c5ad", "LightMap": "ce965b0d"}, "47634": {"Diffuse": "24e4c5ad", "LightMap": "ce965b0d"}}}
        }
    },
    "Hook": {
        "1.6": {
            "Hair": {"draw_vb": ["53d0ba6a"], "position_vb": ["2c0285e5"], "blend_vb": ["516052b3"], "texcoord_vb": ["f67df2a1"], "ib": ["51a1f5de"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "fcd7ee7b", "LightMap": "a8e81b3a"}}},
            "Head": {"draw_vb": ["e0aa46af"], "position_vb": ["7d70c461"], "blend_vb": ["0a410eec"], "texcoord_vb": ["8d0292d1"], "ib": ["47006028"], "object_indexes": [0, 12024], "texture_hashes": {"0": {"Diffuse": "d76e33a6", "LightMap": "bb5905b2"}, "12024": {"Diffuse": "46bc1883", "LightMap": "bb5905b2"}}},
            "Body": {"draw_vb": ["b0960adf"], "position_vb": ["0361b6bf"], "blend_vb": ["b11a101a"], "texcoord_vb": ["f1788f95"], "ib": ["26276c57"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "b8d85743", "LightMap": "a49680b5"}}}
        },
        "2.0": {
            "Hair": {"draw_vb": ["53d0ba6a"], "position_vb": ["2c0285e5"], "blend_vb": ["516052b3"], "texcoord_vb": ["f67df2a1"], "ib": ["51a1f5de"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "fcd7ee7b", "LightMap": "a8e81b3a"}}},
            "Head": {"draw_vb": ["e0aa46af"], "position_vb": ["7d70c461"], "blend_vb": ["0a410eec"], "texcoord_vb": ["8d0292d1"], "ib": ["47006028"], "object_indexes": [0, 12024], "texture_hashes": {"0": {"Diffuse": "d76e33a6"}, "12024": {}}},
            "Body": {"draw_vb": ["b0960adf"], "position_vb": ["9d68704b"], "blend_vb": ["cf732951"], "texcoord_vb": ["59ccb47b"], "ib": ["0c614d18"], "object_indexes": [0, 42189], "texture_hashes": {"0": {"Diffuse": "b8d85743", "LightMap": "a49680b5"}, "42189": {"Diffuse": "b8d85743", "LightMap": "a49680b5"}}}
        }
    },
    "Huohuo": {
        "1.6": {
            "Hair": {"draw_vb": ["d4259612"], "position_vb": ["21b42643"], "blend_vb": ["6a7c7d6d"], "texcoord_vb": ["99b2082e"], "ib": ["04dc5786"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "f8d072c0", "LightMap": "c0f8d106"}}},
            "Head": {"draw_vb": ["96d65244"], "position_vb": ["7c8be987"], "blend_vb": ["c9bc7a6e"], "texcoord_vb": ["b38a4699"], "ib": ["e8600429"], "object_indexes": [0, 11970], "texture_hashes": {"0": {"Diffuse": "7dbe20be", "LightMap": "bb5905b2"}, "11970": {"Diffuse": "2da564b0", "LightMap": "bb5905b2"}}},
            "Body": {"draw_vb": ["d9ac0987"], "position_vb": ["6a5bb5e7"], "blend_vb": ["9e43a9e2"], "texcoord_vb": ["47dbd6aa"], "ib": ["f05d31fb"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "70d3fdb7", "LightMap": "6e5470a5"}}}
        },
        "2.0": {
            "Hair": {"draw_vb": ["d4259612"], "position_vb": ["21b42643"], "blend_vb": ["6a7c7d6d"], "texcoord_vb": ["99b2082e"], "ib": ["04dc5786"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "f8d072c0", "LightMap": "c0f8d106"}}},
            "Head": {"draw_vb": ["96d65244"], "position_vb": ["7c8be987"], "blend_vb": ["c9bc7a6e"], "texcoord_vb": ["b38a4699"], "ib": ["e8600429"], "object_indexes": [0, 11970], "texture_hashes": {"0": {"Diffuse": "7dbe20be"}, "11970": {}}},
            "Body": {"draw_vb": ["67a078bd"], "position_vb": ["d457c4dd"], "blend_vb": ["a1b1aafa"], "texcoord_vb": ["2a306f9c"], "ib": ["e9aecd0b"], "object_indexes": [0, 45165], "texture_hashes": {"0": {"Diffuse": "70d3fdb7", "LightMap": "6e5470a5"}, "45165": {"Diffuse": "70d3fdb7", "LightMap": "6e5470a5"}}}
        }
    },
    "Jingliu": {
        "1.6": {
            "Hair": {"draw_vb": ["11ff289a"], "position_vb": ["35f278be"], "blend_vb": ["ae0df48a"], "texcoord_vb": ["7333f114"], "ib": ["afec4cc3"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "1bc1cfa0", "LightMap": "fbcefb7e"}}},
            "Head": {"draw_vb": ["953e1172"], "position_vb": ["6f96493b"], "blend_vb": ["ecf0b54f"], "texcoord_vb": ["05e20809"], "ib": ["42f6df0c"], "object_indexes": [0, 11244], "texture_hashes": {"0": {"Diffuse": "c36ab82e", "LightMap": "bb5905b2"}, "11244": {"Diffuse": "4643efe8", "LightMap": "bb5905b2"}}},
            "Body": {"draw_vb": ["73de6056"], "position_vb": ["c029dc36"], "blend_vb": ["91513a16"], "texcoord_vb": ["81c023e7"], "ib": ["5564183c"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "bdbc6dce", "LightMap": "5f55eaff"}}}
        },
        "2.0": {
            "Hair": {"draw_vb": ["11ff289a"], "position_vb": ["35f278be"], "blend_vb": ["ae0df48a"], "texcoord_vb": ["7333f114"], "ib": ["afec4cc3"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "1bc1cfa0", "LightMap": "fbcefb7e"}}},
            "Head": {"draw_vb": ["953e1172"], "position_vb": ["6f96493b"], "blend_vb": ["ecf0b54f"], "texcoord_vb": ["05e20809"], "ib": ["42f6df0c"], "object_indexes": [0, 11244], "texture_hashes": {"0": {"Diffuse": "c36ab82e"}, "11244": {}}},
            "Body": {"draw_vb": ["73de6056"], "position_vb": ["c029dc36"], "blend_vb": ["cb320050"], "texcoord_vb": ["ba517fa0"], "ib": ["e8d31b6a"], "object_indexes": [0, 51096], "texture_hashes": {"0": {"Diffuse": "bdbc6dce", "LightMap": "5f55eaff"}, "51096": {"Diffuse": "bdbc6dce", "LightMap": "5f55eaff"}}}
        }
    },
    "JingYuan": {
        "1.6": {
            "Hair": {"draw_vb": ["457fc548"], "position_vb": ["31319f5f"], "blend_vb": ["e1d746fc"], "texcoord_vb": ["f45ac261"], "ib": ["09c6261f"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "1da0a14c", "LightMap": "97eb13d9"}}},
            "Head": {"draw_vb": ["061dd140"], "position_vb": ["ee205a7b"], "blend_vb": ["207aadaa"], "texcoord_vb": ["7c112f46"], "ib": ["22147cfe"], "object_indexes": [0, 12666], "texture_hashes": {"0": {"Diffuse": "7dc71e05", "LightMap": "bb5905b2"}, "12666": {"Diffuse": "7976e48f", "LightMap": "bb5905b2"}}},
            "Body": {"draw_vb": ["baaa1347"], "position_vb": ["095daf27"], "blend_vb": ["060ee146"], "texcoord_vb": ["8f1a29cf"], "ib": ["1be11c4f"], "object_indexes": [0, 17772], "texture_hashes": {"0": {"Diffuse": "48c0277a", "LightMap": "7dfa92fa"}, "17772": {"Diffuse": "fd74f596", "LightMap": "9fe0c156"}}}
        },
        "2.0": {
            "Hair": {"draw_vb": ["457fc548"], "position_vb": ["31319f5f"], "blend_vb": ["e1d746fc"], "texcoord_vb": ["f45ac261"], "ib": ["09c6261f"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "1da0a14c", "LightMap": "97eb13d9"}}},
            "Head": {"draw_vb": ["061dd140"], "position_vb": ["ee205a7b"], "blend_vb": ["207aadaa"], "texcoord_vb": ["7c112f46"], "ib": ["22147cfe"], "object_indexes": [0, 12666], "texture_hashes": {"0": {"Diffuse": "7dc71e05"}, "12666": {}}},
            "Body": {"draw_vb": ["baaa1347"], "position_vb": ["095daf27"], "blend_vb": ["f4f17fb3"], "texcoord_vb": ["3423e10d"], "ib": ["1240ff30"], "object_indexes": [0, 11505, 17772, 53565], "texture_hashes": {"0": {"Diffuse": "48c0277a", "LightMap": "7dfa92fa"}, "11505": {"Diffuse": "48c0277a", "LightMap": "7dfa92fa"}, "17772": {"Diffuse": "fd74f596", "LightMap": "9fe0c156"}, "53565": {"Diffuse": "fd74f596", "LightMap": "9fe0c156"}}}
        }
    },
    "Kafka": {
        "1.4": {
            "Hair": {"draw_vb": ["132595c5"], "position_vb": ["cdda77a3"], "blend_vb": ["91133916"], "texcoord_vb": ["cd60c900"], "ib": ["f82cf281"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "55d258a5", "LightMap": "dc6aaf17"}}},
            "Head": {"draw_vb": ["48576da3"], "position_vb": ["7cbe836d"], "blend_vb": ["e811b655"], "texcoord_vb": ["7a892b79"], "ib": ["de648f58"], "object_indexes": [0, 11292], "texture_hashes": {"0": {"Diffuse": "1d74e2f5", "LightMap": "bb5905b2"}, "11292": {"Diffuse": "ed4ddd3c", "LightMap": "bb5905b2"}}},
            "Body": {"draw_vb": ["6d45dac8"], "position_vb": ["deb266a8", "38072744"], "blend_vb": ["7da045c8"], "texcoord_vb": ["a6813fd5"], "ib": ["b7401039"], "object_indexes": [0, 16083, 41406], "texture_hashes": {"0": {"Diffuse": "0da4c671", "LightMap": "cc322c0f", "StockingMap": "339785c4"}, "16083": {"Diffuse": "e8e2b6da", "LightMap": "7bd0d180"}, "41406": {"Diffuse": "e8e2b6da"}}}
        },
        "1.6": {
            "Hair": {"draw_vb": ["132595c5"], "position_vb": ["cdda77a3"], "blend_vb": ["91133916"], "texcoord_vb": ["cd60c900"], "ib": ["f82cf281"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "55d258a5", "LightMap": "dc6aaf17"}}},
            "Head": {"draw_vb": ["48576da3"], "position_vb": ["7cbe836d"], "blend_vb": ["e811b655"], "texcoord_vb": ["7a892b79"], "ib": ["de648f58"], "object_indexes": [0, 11292], "texture_hashes": {"0": {"Diffuse": "1d74e2f5", "LightMap": "bb5905b2"}, "11292": {"Diffuse": "ed4ddd3c", "LightMap": "bb5905b2"}}},
            "Body": {"draw_vb": ["e25c6ba9"], "position_vb": ["51abd7c9", "17cb3b3e"], "blend_vb": ["7da045c8"], "texcoord_vb": ["190e483a"], "ib": ["8d847042"], "object_indexes": [0, 16083, 41406], "texture_hashes": {"0": {"Diffuse": "0da4c671", "LightMap": "cc322c0f", "StockingMap": "339785c4"}, "16083": {"Diffuse": "e8e2b6da", "LightMap": "7bd0d180"}, "41406": {"Diffuse": "e8e2b6da"}}}
        },
        "2.0": {
            "Hair": {"draw_vb": ["132595c5"], "position_vb": ["cdda77a3"], "blend_vb": ["91133916"], "texcoord_vb": ["cd60c900"], "ib": ["f82cf281"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "55d258a5", "LightMap": "dc6aaf17"}}},
            "Head": {"draw_vb": ["48576da3"], "position_vb": ["7cbe836d"], "blend_vb": ["e811b655"], "texcoord_vb": ["7a892b79"], "ib": ["de648f58"], "object_indexes": [0, 11292], "texture_hashes": {"0": {"Diffuse": "1d74e2f5"}, "11292": {}}},
            "Body": {"draw_vb": ["6d45dac8"], "position_vb": ["deb266a8", "cd2222f8"], "blend_vb": ["4babbbd9"], "texcoord_vb": ["05ded7f7"], "ib": ["fa23099d"], "object_indexes": [0, 8787, 16083, 35439, 41406], "texture_hashes": {"0": {"Diffuse": "0da4c671", "LightMap": "cc322c0f", "StockingMap": "339785c4"}, "8787": {"Diffuse": "0da4c671", "LightMap": "cc322c0f"}, "16083": {"Diffuse": "e8e2b6da", "LightMap": "7bd0d180"}, "35439": {"Diffuse": "e8e2b6da", "LightMap": "7bd0d180"}, "41406": {"Diffuse": "e8e2b6da"}}}
        }
    },
    "Luka": {
        "1.6": {
            "Hair": {"draw_vb": ["934c42a2"], "position_vb": ["a96bca86"], "blend_vb": ["e98c3d24"], "texcoord_vb": ["0409b34f"], "ib": ["c0c2f99f"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "2427134f", "LightMap": "c6b43fae"}}},
            "Head": {"draw_vb": ["a8cf872d"], "position_vb": ["222b9650"], "blend_vb": ["614df023"], "texcoord_vb": ["846ecb95"], "ib": ["491907cd"], "object_indexes": [0, 13518], "texture_hashes": {"0": {"Diffuse": "4d8ef1d8", "LightMap": "bb5905b2"}, "13518": {"Diffuse": "fd91fe9f", "LightMap": "bb5905b2"}}},
            "Body": {"draw_vb": ["b00c18d4"], "position_vb": ["03fba4b4", "f7d86ef0"], "blend_vb": ["82dc2545"], "texcoord_vb": ["098a46fc"], "ib": ["5332e0c4"], "object_indexes": [0, 28209], "texture_hashes": {"0": {"Diffuse": "5cd5d088", "LightMap": "31724118"}, "28209": {"Diffuse": "148d7790", "LightMap": "58749091"}}}
        },
        "2.0": {
            "Hair": {"draw_vb": ["934c42a2"], "position_vb": ["a96bca86"], "blend_vb": ["e98c3d24"], "texcoord_vb": ["0409b34f"], "ib": ["c0c2f99f"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "2427134f", "LightMap": "c6b43fae"}}},
            "Head": {"draw_vb": ["a8cf872d"], "position_vb": ["222b9650"], "blend_vb": ["614df023"], "texcoord_vb": ["846ecb95"], "ib": ["491907cd"], "object_indexes": [0, 13518], "texture_hashes": {"0": {"Diffuse": "4d8ef1d8"}, "13518": {}}},
            "Body": {"draw_vb": ["b00c18d4"], "position_vb": ["03fba4b4", "3e55d897"], "blend_vb": ["8ddf531a"], "texcoord_vb": ["11dd3da1"], "ib": ["e0c9f7ec"], "object_indexes": [0, 25371, 49992, 52830], "texture_hashes": {"0": {"Diffuse": "3ba22ed5", "LightMap": "31724118"}, "25371": {"Diffuse": "73fa89cd", "LightMap": "58749091"}, "49992": {"Diffuse": "3ba22ed5", "LightMap": "31724118"}, "52830": {"Diffuse": "73fa89cd", "LightMap": "58749091"}}}
        }
    },
    "Luocha": {
        "1.6": {
            "Hair": {"draw_vb": ["ad6bae51"], "position_vb": ["2f7b8290"], "blend_vb": ["5484d0a4"], "texcoord_vb": ["113fec47"], "ib": ["3b85292b"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "17542aca", "LightMap": "dadf8929"}}},
            "Head": {"draw_vb": ["7c78988c"], "position_vb": ["d5f4ef26"], "blend_vb": ["02962a1d"], "texcoord_vb": ["04f68e95"], "ib": ["002b0531"], "object_indexes": [0, 12504], "texture_hashes": {"0": {"Diffuse": "8af54c5d", "LightMap": "bb5905b2"}, "12504": {"Diffuse": "7976e48f", "LightMap": "bb5905b2"}}},
            "Body": {"draw_vb": ["b5c61afb"], "position_vb": ["0631a69b"], "blend_vb": ["0637abd3"], "texcoord_vb": ["a67c4fed"], "ib": ["6c659c20"], "object_indexes": [0, 34437], "texture_hashes": {"0": {"Diffuse": "f9d9adb8", "LightMap": "d8dd2b05"}, "34437": {"Diffuse": "a1fac228", "LightMap": "ff928485"}}}
        },
        "2.0": {
            "Hair": {"draw_vb": ["ad6bae51"], "position_vb": ["2f7b8290"], "blend_vb": ["5484d0a4"], "texcoord_vb": ["113fec47"], "ib": ["3b85292b"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "17542aca", "LightMap": "dadf8929"}}},
            "Head": {"draw_vb": ["7c78988c"], "position_vb": ["d5f4ef26"], "blend_vb": ["02962a1d"], "texcoord_vb": ["04f68e95"], "ib": ["002b0531"], "object_indexes": [0, 12504], "texture_hashes": {"0": {"Diffuse": "8af54c5d"}, "12504": {}}},
            "Body": {"draw_vb": ["194a6495"], "position_vb": ["aabdd8f5"], "blend_vb": ["0a1b224a"], "texcoord_vb": ["80da6fb8"], "ib": ["149a218b"], "object_indexes": [0, 4503, 34437, 45126], "texture_hashes": {"0": {"Diffuse": "f9d9adb8", "LightMap": "d8dd2b05"}, "4503": {"Diffuse": "f9d9adb8", "LightMap": "d8dd2b05"}, "34437": {"Diffuse": "a1fac228", "LightMap": "ff928485"}, "45126": {"Diffuse": "a1fac228", "LightMap": "ff928485"}}}
        }
    },
    "Lynx": {
        "1.6": {
            "Hair": {"draw_vb": ["e46f88d6"], "position_vb": ["7ab99fa3"], "blend_vb": ["195d3f53"], "texcoord_vb": ["9e7242fd"], "ib": ["b1fc6492"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "6d27e7f2", "LightMap": "a874888b"}}},
            "Head": {"draw_vb": ["407d2f48"], "position_vb": ["b636d476"], "blend_vb": ["de5813fa"], "texcoord_vb": ["e7df787a"], "ib": ["7f520a44"], "object_indexes": [0, 12690], "texture_hashes": {"0": {"Diffuse": "3e2ad9b8", "LightMap": "bb5905b2"}, "12690": {"Diffuse": "2da564b0", "LightMap": "bb5905b2"}}},
            "Body": {"draw_vb": ["ba91c796"], "position_vb": ["09667bf6"], "blend_vb": ["a44721dd"], "texcoord_vb": ["8e595209"], "ib": ["e8c4b27f"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "b6019d61", "LightMap": "6cb92f15"}}}
        },
        "2.0": {
            "Hair": {"draw_vb": ["e46f88d6"], "position_vb": ["7ab99fa3"], "blend_vb": ["195d3f53"], "texcoord_vb": ["9e7242fd"], "ib": ["b1fc6492"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "6d27e7f2", "LightMap": "a874888b"}}},
            "Head": {"draw_vb": ["407d2f48"], "position_vb": ["b636d476"], "blend_vb": ["de5813fa"], "texcoord_vb": ["e7df787a"], "ib": ["7f520a44"], "object_indexes": [0, 12690], "texture_hashes": {"0": {"Diffuse": "3e2ad9b8"}, "12690": {}}},
            "Body": {"draw_vb": ["ba91c796"], "position_vb": ["09667bf6"], "blend_vb": ["fa9c73b8"], "texcoord_vb": ["52a44eba"], "ib": ["71647b48"], "object_indexes": [0, 51510], "texture_hashes": {"0": {"Diffuse": "e2bad880", "LightMap": "6cb92f15"}, "51510": {"Diffuse": "e2bad880", "LightMap": "6cb92f15"}}}
        }
    },
    "March7th": {
        "1.6": {
            "Hair": {"draw_vb": ["be2f8ed9"], "position_vb": ["09903e8e"], "blend_vb": ["749c6d11"], "texcoord_vb": ["1ed7e59d"], "ib": ["84ba7549"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "6bd71ad9", "LightMap": "371ca498"}}},
            "Head": {"draw_vb": ["49a6a173"], "position_vb": ["b23869e0"], "blend_vb": ["694f577b"], "texcoord_vb": ["b3665f0b"], "ib": ["2e23a897"], "object_indexes": [0, 13200], "texture_hashes": {"0": {"Diffuse": "2d25d041", "LightMap": "bb5905b2"}, "13200": {"Diffuse": "4643efe8", "LightMap": "bb5905b2"}}},
            "Body": {"draw_vb": ["e6654dbb"], "position_vb": ["5592f1db"], "blend_vb": ["720ef7be"], "texcoord_vb": ["fcef8885"], "ib": ["97ad7623"], "object_indexes": [0, 32502], "texture_hashes": {"0": {"Diffuse": "e6b35ac0", "LightMap": "8c584d30"}, "32502": {"Diffuse": "b57574b3", "LightMap": "2006cd6a"}}}
        },
        "2.0": {
            "Hair": {"draw_vb": ["be2f8ed9"], "position_vb": ["09903e8e"], "blend_vb": ["749c6d11"], "texcoord_vb": ["1ed7e59d"], "ib": ["84ba7549"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "6bd71ad9", "LightMap": "371ca498"}}},
            "Head": {"draw_vb": ["49a6a173"], "position_vb": ["b23869e0"], "blend_vb": ["694f577b"], "texcoord_vb": ["b3665f0b"], "ib": ["2e23a897"], "object_indexes": [0, 13200], "texture_hashes": {"0": {"Diffuse": "2d25d041"}, "13200": {}}},
            "Body": {"draw_vb": ["e6654dbb"], "position_vb": ["5592f1db"], "blend_vb": ["baaeaaf0"], "texcoord_vb": ["ecf4648c"], "ib": ["5212ce68"], "object_indexes": [0, 30828, 41466, 53751], "texture_hashes": {"0": {"Diffuse": "e6b35ac0", "LightMap": "8c584d30"}, "30828": {"Diffuse": "b57574b3", "LightMap": "2006cd6a"}, "41466": {"Diffuse": "b57574b3", "LightMap": "2006cd6a"}, "53751": {"Diffuse": "e6b35ac0", "LightMap": "8c584d30"}}}
        }
    },
    "March7thAlt": {
        "1.6": {
            "Hair": {"draw_vb": ["be2f8ed9"], "position_vb": ["09903e8e"], "blend_vb": ["749c6d11"], "texcoord_vb": ["f9fffc8a"], "ib": ["84ba7549"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "a2e282dd", "LightMap": "371ca498"}}},
            "Head": {"draw_vb": ["49a6a173"], "position_vb": ["b23869e0"], "blend_vb": ["694f577b"], "texcoord_vb": ["b3665f0b"], "ib": ["2e23a897"], "object_indexes": [0, 13200], "texture_hashes": {"0": {"Diffuse": "2d25d041", "LightMap": "bb5905b2"}, "13200": {"Diffuse": "fd91fe9f", "LightMap": "bb5905b2"}}},
            "Body": {"draw_vb": ["36cd2c2b"], "position_vb": ["853a904b"], "blend_vb": ["4407f0e5"], "texcoord_vb": ["c823e074"], "ib": ["c28ecf12"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "20019c94", "LightMap": "e618fe9a"}}}
        }
    },
    "Natasha": {
        "1.6": {
            "Hair": {"draw_vb": ["4eb6efa7"], "position_vb": ["29539b93"], "blend_vb": ["38e692c7"], "texcoord_vb": ["5f44fc0d"], "ib": ["b12335b8"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "595464a6", "LightMap": "abcc21d1"}}},
            "Head": {"draw_vb": ["ad6bae51"], "position_vb": ["4a197424"], "blend_vb": ["94322ac5"], "texcoord_vb": ["29889ad3"], "ib": ["e992b074"], "object_indexes": [0, 11346], "texture_hashes": {"0": {"Diffuse": "5a9597db", "LightMap": "bb5905b2"}, "11346": {"Diffuse": "ed4ddd3c", "LightMap": "bb5905b2"}}},
            "Body": {"draw_vb": ["be164341"], "position_vb": ["0de1ff21", "fc66ad46"], "blend_vb": ["f979cb65"], "texcoord_vb": ["9ac894b4"], "ib": ["005670d8"], "object_indexes": [0, 38907], "texture_hashes": {"0": {"Diffuse": "209f5c65", "LightMap": "bfd47fe8", "StockingMap": "88be8df6"}, "38907": {"Diffuse": "3bd51af4", "LightMap": "2799f499", "StockingMap": "de96634b"}}}
        },
        "2.0": {
            "Hair": {"draw_vb": ["4eb6efa7"], "position_vb": ["29539b93"], "blend_vb": ["38e692c7"], "texcoord_vb": ["5f44fc0d"], "ib": ["b12335b8"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "595464a6", "LightMap": "abcc21d1"}}},
            "Head": {"draw_vb": ["ad6bae51"], "position_vb": ["4a197424"], "blend_vb": ["94322ac5"], "texcoord_vb": ["29889ad3"], "ib": ["e992b074"], "object_indexes": [0, 11346], "texture_hashes": {"0": {"Diffuse": "5a9597db"}, "11346": {}}},
            "Body": {"draw_vb": ["be164341"], "position_vb": ["0de1ff21", "4958a3f3"], "blend_vb": ["23c6f5ac"], "texcoord_vb": ["b9b8b2a1"], "ib": ["68dd15e8"], "object_indexes": [0, 3024, 38907, 45612], "texture_hashes": {"0": {"Diffuse": "209f5c65", "LightMap": "bfd47fe8"}, "3024": {"Diffuse": "209f5c65", "LightMap": "bfd47fe8", "StockingMap": "88be8df6"}, "38907": {"Diffuse": "3bd51af4", "LightMap": "2799f499"}, "45612": {"Diffuse": "3bd51af4", "LightMap": "2799f499", "StockingMap": "de96634b"}}}
        }
    },
    "Pela": {
        "1.6": {
            "Hair": {"draw_vb": ["18d9ad82"], "position_vb": ["fd24333c"], "blend_vb": ["4b1780bb"], "texcoord_vb": ["b7b84af4"], "ib": ["16e76a8a"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "934172e5", "LightMap": "54a11a98"}}},
            "Head": {"draw_vb": ["87f9b9c3"], "position_vb": ["db053da4"], "blend_vb": ["53070a34"], "texcoord_vb": ["615aee40"], "ib": ["9af18b75"], "object_indexes": [0, 12810], "texture_hashes": {"0": {"Diffuse": "0a50c14c", "LightMap": "bb5905b2"}, "12810": {"Diffuse": "2da564b0", "LightMap": "bb5905b2"}}},
            "Body": {"draw_vb": ["79a43d63"], "position_vb": ["ca538103"], "blend_vb": ["e9450be8"], "texcoord_vb": ["6148b897"], "ib": ["f4eb23b2"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "e02d100c", "LightMap": "ffeb1d46", "StockingMap": "8df14d0a"}}}
        },
        "2.0": {
            "Hair": {"draw_vb": ["18d9ad82"], "position_vb": ["fd24333c"], "blend_vb": ["4b1780bb"], "texcoord_vb": ["b7b84af4"], "ib": ["16e76a8a"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "934172e5", "LightMap": "54a11a98"}}},
            "Head": {"draw_vb": ["87f9b9c3"], "position_vb": ["db053da4"], "blend_vb": ["53070a34"], "texcoord_vb": ["615aee40"], "ib": ["9af18b75"], "object_indexes": [0, 12810], "texture_hashes": {"0": {"Diffuse": "0a50c14c"}, "12810": {}}},
            "Body": {"draw_vb": ["79a43d63"], "position_vb": ["ca538103"], "blend_vb": ["b889667f"], "texcoord_vb": ["77a2f3bf"], "ib": ["98dbd548"], "object_indexes": [0, 44043], "texture_hashes": {"0": {"Diffuse": "e02d100c", "LightMap": "ffeb1d46", "StockingMap": "8df14d0a"}, "44043": {"Diffuse": "e02d100c", "LightMap": "ffeb1d46"}}}
        }
    },
    "Pom-Pom": {
        "1.6": {
            "Head": {"draw_vb": ["89346e66"], "position_vb": ["4df12bea"], "blend_vb": ["9e29db14"], "texcoord_vb": ["6747816e"], "ib": ["04bc333b"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "5f74a723", "LightMap": "5ce4bacf"}}},
            "Eyes": {"draw_vb": ["246e67b3"], "position_vb": ["e21c3bb9"], "blend_vb": ["18070922"], "texcoord_vb": ["74c0f049"], "ib": ["255b80a4"], "object_indexes": [0, 2598], "texture_hashes": {"0": {"Diffuse": "5f74a723", "LightMap": "bb5905b2"}, "2598": {"Diffuse": "fd91fe9f", "LightMap": "bb5905b2"}}},
            "Body": {"draw_vb": ["3b30e01d"], "position_vb": ["c558cdd5"], "blend_vb": ["553fbd51"], "texcoord_vb": ["c15ef3fa"], "ib": ["e3369459"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "5f74a723", "LightMap": "5ce4bacf"}}}
        }
    },
    "Qingque": {
        "1.6": {
            "Hair": {"draw_vb": ["77ba9951"], "position_vb": ["926cd87e"], "blend_vb": ["1efcf666"], "texcoord_vb": ["249530e7"], "ib": ["5497a555"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "73fbbace", "LightMap": "48829296"}}},
            "Head": {"draw_vb": ["c997b5ee"], "position_vb": ["968fce83"], "blend_vb": ["8c6fc97d"], "texcoord_vb": ["541c0b11"], "ib": ["1b33c5bd"], "object_indexes": [0, 12258], "texture_hashes": {"0": {"Diffuse": "c2559faf", "LightMap": "bb5905b2"}, "12258": {"Diffuse": "2da564b0", "LightMap": "bb5905b2"}}},
            "Body": {"draw_vb": ["55e1b1f8"], "position_vb": ["e6160d98"], "blend_vb": ["a9f1126b"], "texcoord_vb": ["3a305670"], "ib": ["daafea36"], "object_indexes": [0, 27765], "texture_hashes": {"0": {"Diffuse": "ff995bd0", "LightMap": "2d563efe"}, "27765": {"Diffuse": "149c086c", "LightMap": "2b135afe"}}}
        },
        "2.0": {
            "Hair": {"draw_vb": ["77ba9951"], "position_vb": ["926cd87e"], "blend_vb": ["1efcf666"], "texcoord_vb": ["249530e7"], "ib": ["5497a555"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "73fbbace", "LightMap": "48829296"}}},
            "Head": {"draw_vb": ["c997b5ee"], "position_vb": ["968fce83"], "blend_vb": ["8c6fc97d"], "texcoord_vb": ["541c0b11"], "ib": ["1b33c5bd"], "object_indexes": [0, 12258], "texture_hashes": {"0": {"Diffuse": "c2559faf"}, "12258": {}}},
            "Body": {"draw_vb": ["55e1b1f8"], "position_vb": ["e6160d98"], "blend_vb": ["05c192d9"], "texcoord_vb": ["cc2db614"], "ib": ["0a82ceb7"], "object_indexes": [0, 23730, 27573, 45615], "texture_hashes": {"0": {"Diffuse": "ff995bd0", "LightMap": "2d563efe"}, "23730": {"Diffuse": "ff995bd0", "LightMap": "2d563efe"}, "27573": {"Diffuse": "149c086c"}, "45615": {"Diffuse": "149c086c", "LightMap": "2b135afe"}}}
        }
    },
    "RuanMei": {
        "1.6": {
            "Hair": {"draw_vb": ["99361f97"], "position_vb": ["7ed84bde"], "blend_vb": ["3b0cb896"], "texcoord_vb": ["e7362533"], "ib": ["5f7f8629"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "f6491dae", "LightMap": "45e0fe2c"}}},
            "Head": {"draw_vb": ["921846ab"], "position_vb": ["5a981b24"], "blend_vb": ["490a691b"], "texcoord_vb": ["41ff990f"], "ib": ["d25009fb"], "object_indexes": [0, 11790], "texture_hashes": {"0": {"Diffuse": "42e14c57"}, "11790": {}}},
            "Body": {"draw_vb": ["18bd4eab"], "position_vb": ["ab4af2cb", "7e4f7890"], "blend_vb": ["2d3d915a"], "texcoord_vb": ["6f3b9090"], "ib": ["93e2e265"], "object_indexes": [0, 55722, 68382], "texture_hashes": {"0": {"Diffuse": "35bf6c19", "LightMap": "c984b1e6"}, "55722": {"Diffuse": "35bf6c19", "LightMap": "c984b1e6"}, "68382": {"Diffuse": "35bf6c19", "LightMap": "c984b1e6"}}}
        },
        "2.0": {
            "Hair": {"draw_vb": ["99361f97"], "position_vb": ["7ed84bde"], "blend_vb": ["3b0cb896"], "texcoord_vb": ["e7362533"], "ib": ["5f7f8629"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "f6491dae", "LightMap": "45e0fe2c"}}},
            "Head": {"draw_vb": ["921846ab"], "position_vb": ["5a981b24"], "blend_vb": ["490a691b"], "texcoord_vb": ["41ff990f"], "ib": ["d25009fb"], "object_indexes": [0, 11790], "texture_hashes": {"0": {"Diffuse": "b3ddcd02"}, "11790": {}}},
            "Body": {"draw_vb": ["18bd4eab"], "position_vb": ["ab4af2cb", "7e4f7890"], "blend_vb": ["2d3d915a"], "texcoord_vb": ["803d3eda"], "ib": ["93e2e265"], "object_indexes": [0, 55722, 68382], "texture_hashes": {"0": {"Diffuse": "fe8145b1", "LightMap": "9b63577a"}, "55722": {"Diffuse": "fe8145b1", "LightMap": "9b63577a"}, "68382": {"Diffuse": "fe8145b1", "LightMap": "9b63577a"}}}
        }
    },
    "Sampo": {
        "1.6": {
            "Hair": {"draw_vb": ["75824b32"], "position_vb": ["e07731c5"], "blend_vb": ["2d7aefc0"], "texcoord_vb": ["529994b6"], "ib": ["d2e6ad9b"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "ec28a787", "LightMap": "22c6ec2c"}}},
            "Head": {"draw_vb": ["6656406f"], "position_vb": ["3b4bdc1f"], "blend_vb": ["f3f0c980"], "texcoord_vb": ["53b95bb4"], "ib": ["20994839"], "object_indexes": [0, 13758], "texture_hashes": {"0": {"Diffuse": "3095d3d1", "LightMap": "bb5905b2"}, "13758": {"Diffuse": "7976e48f", "LightMap": "bb5905b2"}}},
            "Body": {"draw_vb": ["8d3b5179"], "position_vb": ["3ecced19"], "blend_vb": ["2bdcc496"], "texcoord_vb": ["a81589e4"], "ib": ["3ac42f7d"], "object_indexes": [0, 20637], "texture_hashes": {"0": {"Diffuse": "85c01194", "LightMap": "e15ccf04"}, "20637": {"Diffuse": "92065503", "LightMap": "333b2634"}}}
        },
        "2.0": {
            "Hair": {"draw_vb": ["75824b32"], "position_vb": ["e07731c5"], "blend_vb": ["2d7aefc0"], "texcoord_vb": ["529994b6"], "ib": ["d2e6ad9b"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "ec28a787", "LightMap": "22c6ec2c"}}},
            "Head": {"draw_vb": ["6656406f"], "position_vb": ["3b4bdc1f"], "blend_vb": ["f3f0c980"], "texcoord_vb": ["53b95bb4"], "ib": ["20994839"], "object_indexes": [0, 13758], "texture_hashes": {"0": {"Diffuse": "3095d3d1"}, "13758": {}}},
            "Body": {"draw_vb": ["8d3b5179"], "position_vb": ["3ecced19"], "blend_vb": ["2bdcc496"], "texcoord_vb": ["a81589e4"], "ib": ["3ac42f7d"], "object_indexes": [0, 20637], "texture_hashes": {"0": {"Diffuse": "85c01194", "LightMap": "e15ccf04"}, "20637": {"Diffuse": "92065503", "LightMap": "333b2634"}}}
        }
    },
    "Seele": {
        "1.6": {
            "Hair": {"draw_vb": ["c6e91591"], "position_vb": ["0eec1b57"], "blend_vb": ["a9013cae"], "texcoord_vb": ["7d1427db"], "ib": ["63384110"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "8f3bec58", "LightMap": "4122931f"}}},
            "Head": {"draw_vb": ["4bf88970"], "position_vb": ["e1a2635f"], "blend_vb": ["e9ffad95"], "texcoord_vb": ["56767546"], "ib": ["06affad8"], "object_indexes": [0, 11802], "texture_hashes": {"0": {"Diffuse": "ef4ec36c", "LightMap": "bb5905b2"}, "11802": {"Diffuse": "4643efe8", "LightMap": "bb5905b2"}}},
            "Body": {"draw_vb": ["45f1986e"], "position_vb": ["f606240e"], "blend_vb": ["3cad9d77"], "texcoord_vb": ["41943cc6"], "ib": ["eb699635"], "object_indexes": [0, 19968], "texture_hashes": {"0": {"Diffuse": "8daeb19c", "LightMap": "b06965df"}, "19968": {"Diffuse": "1747ac60", "LightMap": "32df70e0"}}}
        },
        "2.0": {
            "Hair": {"draw_vb": ["c6e91591"], "position_vb": ["0eec1b57"], "blend_vb": ["a9013cae"], "texcoord_vb": ["7d1427db"], "ib": ["63384110"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "8f3bec58", "LightMap": "4122931f"}}},
            "Head": {"draw_vb": ["4bf88970"], "position_vb": ["e1a2635f"], "blend_vb": ["e9ffad95"], "texcoord_vb": ["56767546"], "ib": ["06affad8"], "object_indexes": [0, 11802], "texture_hashes": {"0": {"Diffuse": "ef4ec36c"}, "11802": {}}},
            "Body": {"draw_vb": ["45f1986e"], "position_vb": ["f606240e"], "blend_vb": ["8a952009"], "texcoord_vb": ["fe54239f"], "ib": ["6a522a54"], "object_indexes": [0, 11550, 19968, 49764], "texture_hashes": {"0": {"Diffuse": "8daeb19c", "LightMap": "b06965df"}, "11550": {"Diffuse": "8daeb19c", "LightMap": "b06965df"}, "19968": {"Diffuse": "1747ac60", "LightMap": "32df70e0"}, "49764": {"Diffuse": "1747ac60", "LightMap": "32df70e0"}}}
        }
    },
    "Serval": {
        "1.6": {
            "Hair": {"draw_vb": ["403c9fe7"], "position_vb": ["591d16e1"], "blend_vb": ["5bca39c4"], "texcoord_vb": ["9c78f999"], "ib": ["3c2acced"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "59d7157b", "LightMap": "86144243"}}},
            "Head": {"draw_vb": ["d28049f2"], "position_vb": ["2de93d4b"], "blend_vb": ["876b2a8c"], "texcoord_vb": ["10c64376"], "ib": ["a42d6234"], "object_indexes": [0, 11670], "texture_hashes": {"0": {"Diffuse": "d00782c7", "LightMap": "bb5905b2"}, "11670": {"Diffuse": "ed4ddd3c", "LightMap": "bb5905b2"}}},
            "Body": {"draw_vb": ["8bc0ab8d"], "position_vb": ["383717ed", "c71fc0d0"], "blend_vb": ["7354c6d3"], "texcoord_vb": ["35e3d214"], "ib": ["44885792"], "object_indexes": [0, 30048], "texture_hashes": {"0": {"Diffuse": "8d159053", "LightMap": "7e8fa12b", "StockingMap": "6efdb42c"}, "30048": {"Diffuse": "269745d0", "LightMap": "725d36ab"}}}
        },
        "2.0": {
            "Hair": {"draw_vb": ["403c9fe7"], "position_vb": ["591d16e1"], "blend_vb": ["5bca39c4"], "texcoord_vb": ["9c78f999"], "ib": ["3c2acced"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "59d7157b", "LightMap": "86144243"}}},
            "Head": {"draw_vb": ["d28049f2"], "position_vb": ["2de93d4b"], "blend_vb": ["876b2a8c"], "texcoord_vb": ["10c64376"], "ib": ["a42d6234"], "object_indexes": [0, 11670], "texture_hashes": {"0": {"Diffuse": "d00782c7"}, "11670": {}}},
            "Body": {"draw_vb": ["8bc0ab8d"], "position_vb": ["383717ed", "1bdfe263"], "blend_vb": ["ab709ef7"], "texcoord_vb": ["86d77809"], "ib": ["f092876d"], "object_indexes": [0, 13731, 30048, 58380], "texture_hashes": {"0": {"Diffuse": "8d159053", "LightMap": "7e8fa12b"}, "13731": {"Diffuse": "8d159053", "LightMap": "7e8fa12b", "StockingMap": "6efdb42c"}, "30048": {"Diffuse": "269745d0", "LightMap": "725d36ab"}, "58380": {"Diffuse": "269745d0", "LightMap": "725d36ab"}}}
        }
    },
    "SilverWolf": {
        "1.6": {
            "Hair": {"draw_vb": ["d28049f2"], "position_vb": ["b2d04673"], "blend_vb": ["1ffdd958"], "texcoord_vb": ["6f9922fe"], "ib": ["3608ba80"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "56893677", "LightMap": "dd608b21"}}},
            "Head": {"draw_vb": ["bcfb045b"], "position_vb": ["314115a3"], "blend_vb": ["2cf46858"], "texcoord_vb": ["e8250e7e"], "ib": ["9df63c26"], "object_indexes": [0, 12630], "texture_hashes": {"0": {"Diffuse": "d99747d7", "LightMap": "bb5905b2"}, "12630": {"Diffuse": "2da564b0", "LightMap": "bb5905b2"}}},
            "Body": {"draw_vb": ["429574bd"], "position_vb": ["f162c8dd"], "blend_vb": ["a9958daa"], "texcoord_vb": ["2e053525"], "ib": ["729de5d2"], "object_indexes": [0, 64392], "texture_hashes": {"0": {"Diffuse": "76d6dd31", "LightMap": "84b3170b"}, "64392": {"Diffuse": "76d6dd31", "LightMap": "84b3170b"}}}
        },
        "2.0": {
            "Hair": {"draw_vb": ["d28049f2"], "position_vb": ["b2d04673"], "blend_vb": ["1ffdd958"], "texcoord_vb": ["6f9922fe"], "ib": ["3608ba80"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "56893677", "LightMap": "dd608b21"}}},
            "Head": {"draw_vb": ["bcfb045b"], "position_vb": ["314115a3"], "blend_vb": ["2cf46858"], "texcoord_vb": ["e8250e7e"], "ib": ["9df63c26"], "object_indexes": [0, 12630], "texture_hashes": {"0": {"Diffuse": "d99747d7"}, "12630": {}}},
            "Body": {"draw_vb": ["6bb20ea8"], "position_vb": ["d845b2c8"], "blend_vb": ["21ff348c"], "texcoord_vb": ["ab13f8b8"], "ib": ["e8f10ab3"], "object_indexes": [0, 63549, 63663], "texture_hashes": {"0": {"Diffuse": "76d6dd31", "LightMap": "84b3170b"}, "63549": {"Diffuse": "76d6dd31", "LightMap": "84b3170b"}, "63663": {}}}
        }
    },
    "Sushang": {
        "1.6": {
            "Hair": {"draw_vb": ["86eff764"], "position_vb": ["c87cf153"], "blend_vb": ["38293906"], "texcoord_vb": ["72cdd5d6"], "ib": ["993cd03d"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "95e614e5", "LightMap": "728565ee"}}},
            "Head": {"draw_vb": ["eccf68bc"], "position_vb": ["ad69421b"], "blend_vb": ["d0568383"], "texcoord_vb": ["abd732fd"], "ib": ["cae63fba"], "object_indexes": [0, 12210], "texture_hashes": {"0": {"Diffuse": "9d7ea82f", "LightMap": "bb5905b2"}, "12210": {"Diffuse": "4643efe8", "LightMap": "bb5905b2"}}},
            "Body": {"draw_vb": ["7f1e869c"], "position_vb": ["cce93afc"], "blend_vb": ["cbe0de86"], "texcoord_vb": ["59a0b558"], "ib": ["d765c517"], "object_indexes": [0, 30774], "texture_hashes": {"0": {"Diffuse": "e4ccda3f", "LightMap": "653b35cd"}, "30774": {"Diffuse": "4724e9c1", "LightMap": "d2e9d4dc"}}}
        },
        "2.0": {
            "Hair": {"draw_vb": ["86eff764"], "position_vb": ["c87cf153"], "blend_vb": ["38293906"], "texcoord_vb": ["72cdd5d6"], "ib": ["993cd03d"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "95e614e5", "LightMap": "728565ee"}}},
            "Head": {"draw_vb": ["eccf68bc"], "position_vb": ["ad69421b"], "blend_vb": ["d0568383"], "texcoord_vb": ["abd732fd"], "ib": ["cae63fba"], "object_indexes": [0, 12210], "texture_hashes": {"0": {"Diffuse": "9d7ea82f"}, "12210": {}}},
            "Body": {"draw_vb": ["7f1e869c"], "position_vb": ["cce93afc"], "blend_vb": ["f30f2d7f"], "texcoord_vb": ["23dc010c"], "ib": ["4b22391b"], "object_indexes": [0, 3531, 30774, 44049], "texture_hashes": {"0": {"Diffuse": "e4ccda3f", "LightMap": "653b35cd"}, "3531": {"Diffuse": "e4ccda3f", "LightMap": "653b35cd"}, "30774": {"Diffuse": "4724e9c1", "LightMap": "d2e9d4dc"}, "44049": {"Diffuse": "4724e9c1", "LightMap": "d2e9d4dc"}}}
        }
    },
    "Tingyun": {
        "1.3": {
            "Hair": {"draw_vb": ["0d41cc95"], "position_vb": ["be07554f"], "blend_vb": ["44cee658"], "texcoord_vb": ["e49b7d5a"], "ib": ["73997af9"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "02a81179", "LightMap": "fa9143b8"}}},
            "Head": {"draw_vb": ["7d4f8bae"], "position_vb": ["f9fa713f"], "blend_vb": ["ff6fdae4"], "texcoord_vb": ["a3f8cc95"], "ib": ["1ddef8da"], "object_indexes": [0, 12546], "texture_hashes": {"0": {"Diffuse": "bdfd3d71", "LightMap": "bb5905b2"}, "12546": {"Diffuse": "4643efe8", "LightMap": "bb5905b2"}}},
            "Body": {"draw_vb": ["6a4333dc"], "position_vb": ["d9b48fbc"], "blend_vb": ["05df803f"], "texcoord_vb": ["9bf82eaa"], "ib": ["351d8570"], "object_indexes": [0, 16053, 59736], "texture_hashes": {"0": {"Diffuse": "77ddf35c", "LightMap": "1870a9cb"}, "16053": {"Diffuse": "1cbf0500", "LightMap": "6e205d4e"}, "59736": {"Diffuse": "77ddf35c"}}}
        },
        "1.6": {
            "Hair": {"draw_vb": ["0d41cc95"], "position_vb": ["be07554f"], "blend_vb": ["44cee658"], "texcoord_vb": ["e49b7d5a"], "ib": ["73997af9"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "02a81179", "LightMap": "fa9143b8"}}},
            "Head": {"draw_vb": ["7d4f8bae"], "position_vb": ["f9fa713f"], "blend_vb": ["ff6fdae4"], "texcoord_vb": ["a3f8cc95"], "ib": ["1ddef8da"], "object_indexes": [0, 12546], "texture_hashes": {"0": {"Diffuse": "bdfd3d71", "LightMap": "bb5905b2"}, "12546": {"Diffuse": "4643efe8", "LightMap": "bb5905b2"}}},
            "Body": {"draw_vb": ["6a4333dc"], "position_vb": ["d9b48fbc"], "blend_vb": ["05df803f"], "texcoord_vb": ["9bf82eaa"], "ib": ["351d8570"], "object_indexes": [0, 16053, 59736], "texture_hashes": {"0": {"Diffuse": "77ddf35c", "LightMap": "547497fb"}, "16053": {"Diffuse": "1cbf0500", "LightMap": "73fad5f5"}, "59736": {"Diffuse": "77ddf35c"}}}
        },
        "2.0": {
            "Hair": {"draw_vb": ["0d41cc95"], "position_vb": ["be07554f"], "blend_vb": ["44cee658"], "texcoord_vb": ["e49b7d5a"], "ib": ["73997af9"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "02a81179", "LightMap": "fa9143b8"}}},
            "Head": {"draw_vb": ["7d4f8bae"], "position_vb": ["f9fa713f"], "blend_vb": ["ff6fdae4"], "texcoord_vb": ["a3f8cc95"], "ib": ["1ddef8da"], "object_indexes": [0, 12546], "texture_hashes": {"0": {"Diffuse": "bdfd3d71"}, "12546": {}}},
            "Body": {"draw_vb": ["6a4333dc"], "position_vb": ["d9b48fbc"], "blend_vb": ["069ee84c"], "texcoord_vb": ["f83ec867"], "ib": ["da59600b"], "object_indexes": [0, 10905, 53229, 54588, 59736], "texture_hashes": {"0": {"Diffuse": "77ddf35c", "LightMap": "547497fb"}, "10905": {"Diffuse": "1cbf0500", "LightMap": "73fad5f5"}, "53229": {"Diffuse": "1cbf0500", "LightMap": "73fad5f5"}, "54588": {"Diffuse": "77ddf35c", "LightMap": "547497fb"}, "59736": {"Diffuse": "77ddf35c"}}}
        }
    },
    "Topaz": {
        "1.6": {
            "Hair": {"draw_vb": ["0dd40a0b"], "position_vb": ["7fac28de"], "blend_vb": ["77cef0b5"], "texcoord_vb": ["b8ec605d"], "ib": ["f1a4401b"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "943bf9d3", "LightMap": "67df29ec"}}},
            "Head": {"draw_vb": ["7457372c"], "position_vb": ["e0b28d05"], "blend_vb": ["78012798"], "texcoord_vb": ["8e86100d"], "ib": ["f866094a"], "object_indexes": [0, 12186], "texture_hashes": {"0": {"Diffuse": "fea9fff4", "LightMap": "bb5905b2"}, "12186": {"Diffuse": "4643efe8", "LightMap": "bb5905b2"}}},
            "Body": {"draw_vb": ["9d5cd14d"], "position_vb": ["2eab6d2d", "6f354853"], "blend_vb": ["0cbb1344"], "texcoord_vb": ["24212bf6"], "ib": ["ae42518c"], "object_indexes": [0, 21645], "texture_hashes": {"0": {"Diffuse": "96f5e350", "LightMap": "6a0ee180"}, "21645": {"Diffuse": "68b887db", "LightMap": "924edd3e"}}}
        },
        "2.0": {
            "Hair": {"draw_vb": ["0dd40a0b"], "position_vb": ["7fac28de"], "blend_vb": ["77cef0b5"], "texcoord_vb": ["b8ec605d"], "ib": ["f1a4401b"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "943bf9d3", "LightMap": "67df29ec"}}},
            "Head": {"draw_vb": ["7457372c"], "position_vb": ["e0b28d05"], "blend_vb": ["78012798"], "texcoord_vb": ["8e86100d"], "ib": ["f866094a"], "object_indexes": [0, 12186], "texture_hashes": {"0": {"Diffuse": "fea9fff4"}, "12186": {}}},
            "Body": {"draw_vb": ["9d5cd14d"], "position_vb": ["2eab6d2d", "71d39d95"], "blend_vb": ["55ef95d4"], "texcoord_vb": ["436288c9"], "ib": ["b52297bf"], "object_indexes": [0, 18327, 21645, 45078], "texture_hashes": {"0": {"Diffuse": "96f5e350", "LightMap": "6a0ee180"}, "18327": {"Diffuse": "96f5e350", "LightMap": "6a0ee180"}, "21645": {"Diffuse": "68b887db", "LightMap": "924edd3e"}, "45078": {"Diffuse": "68b887db", "LightMap": "924edd3e"}}}
        }
    },
    "Welt": {
        "1.6": {
            "Hair": {"draw_vb": ["25f28b95"], "position_vb": ["c13c202e"], "blend_vb": ["34e99315"], "texcoord_vb": ["78ca8241"], "ib": ["bfa0a6b3"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "6a8dcc20", "LightMap": "cb4839db"}}},
            "Head": {"draw_vb": ["a6cab8a7"], "position_vb": ["8cad004f"], "blend_vb": ["0aafd819"], "texcoord_vb": ["c0c1ce3c"], "ib": ["42e7b8be"], "object_indexes": [0, 12102], "texture_hashes": {"0": {"Diffuse": "58db3a4d", "LightMap": "cb4839db"}, "12102": {"Diffuse": "7976e48f", "LightMap": "cb4839db"}}},
            "Body": {"draw_vb": ["1dea5b29"], "position_vb": ["fef626ce"], "blend_vb": ["80bf3d62"], "texcoord_vb": ["723e0365"], "ib": ["374ac8a9"], "object_indexes": [0, 30588], "texture_hashes": {"0": {"Diffuse": "c89a97aa", "LightMap": "b63f51eb"}, "30588": {"Diffuse": "5c9711f2", "LightMap": "3dbb2ae6"}}}
        },
        "2.0": {
            "Hair": {"draw_vb": ["25f28b95"], "position_vb": ["c13c202e"], "blend_vb": ["34e99315"], "texcoord_vb": ["78ca8241"], "ib": ["bfa0a6b3"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "6a8dcc20", "LightMap": "2258cc03"}}},
            "Head": {"draw_vb": ["a6cab8a7"], "position_vb": ["8cad004f"], "blend_vb": ["0aafd819"], "texcoord_vb": ["c0c1ce3c"], "ib": ["42e7b8be"], "object_indexes": [0, 12102], "texture_hashes": {"0": {"Diffuse": "58db3a4d"}, "12102": {}}},
            "Body": {"draw_vb": ["1dea5b29"], "position_vb": ["31c9604b"], "blend_vb": ["0835494f"], "texcoord_vb": ["0ab3a636"], "ib": ["d15987b1"], "object_indexes": [0, 30588, 46620], "texture_hashes": {"0": {"Diffuse": "c89a97aa", "LightMap": "b63f51eb"}, "30588": {"Diffuse": "5c9711f2", "LightMap": "3dbb2ae6"}, "46620": {"Diffuse": "5c9711f2", "LightMap": "3dbb2ae6"}}}
        }
    },
    "Xueyi": {
        "1.6": {
            "Hair": {"draw_vb": ["4a753694"], "position_vb": ["5ad7108a"], "blend_vb": ["e0f8ce61"], "texcoord_vb": ["44b31620"], "ib": ["bef9c8df"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "952c20b8", "LightMap": "dbb181aa"}}},
            "Head": {"draw_vb": ["2e4a1f92"], "position_vb": ["acec2843"], "blend_vb": ["4aab3325"], "texcoord_vb": ["736c6480"], "ib": ["1803964c"], "object_indexes": [0, 10902], "texture_hashes": {"0": {"Diffuse": "3c0e2e71"}, "10902": {}}},
            "Body": {"draw_vb": ["939c3a90"], "position_vb": ["206b86f0", "77b78d33"], "blend_vb": ["2307095b"], "texcoord_vb": ["2c096545"], "ib": ["9f040cd3"], "object_indexes": [0, 39129], "texture_hashes": {"0": {"Diffuse": "ad22f871", "LightMap": "2e328427"}, "39129": {"Diffuse": "957cf6d9", "LightMap": "76f171f5"}}}
        },
        "2.0": {
            "Hair": {"draw_vb": ["4a753694"], "position_vb": ["5ad7108a"], "blend_vb": ["e0f8ce61"], "texcoord_vb": ["44b31620"], "ib": ["bef9c8df"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "952c20b8", "LightMap": "dbb181aa"}}},
            "Head": {"draw_vb": ["2e4a1f92"], "position_vb": ["acec2843"], "blend_vb": ["4aab3325"], "texcoord_vb": ["736c6480"], "ib": ["1803964c"], "object_indexes": [0, 10902], "texture_hashes": {"0": {"Diffuse": "3c0e2e71"}, "10902": {}}},
            "Body": {"draw_vb": ["939c3a90"], "position_vb": ["206b86f0", "8936451b"], "blend_vb": ["9127a7b3"], "texcoord_vb": ["03ff3d10"], "ib": ["af2983dd"], "object_indexes": [0, 31986, 39129, 54279], "texture_hashes": {"0": {"Diffuse": "ad22f871", "LightMap": "2e328427"}, "31986": {"Diffuse": "ad22f871", "LightMap": "2e328427"}, "39129": {"Diffuse": "957cf6d9", "LightMap": "76f171f5"}, "54279": {"Diffuse": "957cf6d9", "LightMap": "76f171f5"}}}
        }
    },
    "Yanqing": {
        "1.3": {
            "Hair": {"draw_vb": ["5b021ee9"], "position_vb": ["e0d7d970"], "blend_vb": ["ae9555ea"], "texcoord_vb": ["ea81180d"], "ib": ["b809aefa"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "14629990", "LightMap": "0519a715"}}},
            "Head": {"draw_vb": ["ed7ceec2"], "position_vb": ["994d55ab"], "blend_vb": ["0f91efa2"], "texcoord_vb": ["738ba58f"], "ib": ["6ae41f8f"], "object_indexes": [0, 11040], "texture_hashes": {"0": {"Diffuse": "af6f0aa8", "LightMap": "bb5905b2"}, "11040": {"Diffuse": "dd2d6fde", "LightMap": "bb5905b2"}}},
            "Body": {"draw_vb": ["efd60e3d"], "position_vb": ["5c21b25d", "ef7a4f40"], "blend_vb": ["05ac08a8"], "texcoord_vb": ["6fc50cb8"], "ib": ["c20cd648"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "a3fe2b8f", "LightMap": "e7e004ca"}}}
        },
        "1.6": {
            "Hair": {"draw_vb": ["5b021ee9"], "position_vb": ["e0d7d970"], "blend_vb": ["ae9555ea"], "texcoord_vb": ["ea81180d"], "ib": ["b809aefa"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "14629990", "LightMap": "0519a715"}}},
            "Head": {"draw_vb": ["ed7ceec2"], "position_vb": ["994d55ab"], "blend_vb": ["0f91efa2"], "texcoord_vb": ["738ba58f"], "ib": ["6ae41f8f"], "object_indexes": [0, 11040], "texture_hashes": {"0": {"Diffuse": "af6f0aa8", "LightMap": "bb5905b2"}, "11040": {"Diffuse": "dd2d6fde", "LightMap": "bb5905b2"}}},
            "Body": {"draw_vb": ["efd60e3d"], "position_vb": ["5c21b25d", "ef7a4f40"], "blend_vb": ["05ac08a8"], "texcoord_vb": ["6fc50cb8"], "ib": ["c20cd648"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "4e8f9778", "LightMap": "035f0719"}}}
        },
        "2.0": {
            "Hair": {"draw_vb": ["5b021ee9"], "position_vb": ["e0d7d970"], "blend_vb": ["ae9555ea"], "texcoord_vb": ["ea81180d"], "ib": ["b809aefa"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "14629990", "LightMap": "0519a715"}}},
            "Head": {"draw_vb": ["ed7ceec2"], "position_vb": ["994d55ab"], "blend_vb": ["0f91efa2"], "texcoord_vb": ["738ba58f"], "ib": ["6ae41f8f"], "object_indexes": [0, 11040], "texture_hashes": {"0": {"Diffuse": "af6f0aa8"}, "11040": {}}},
            "Body": {"draw_vb": ["efd60e3d"], "position_vb": ["5c21b25d", "a09059a0"], "blend_vb": ["fd42c2bc"], "texcoord_vb": ["9801327a"], "ib": ["d03803e6"], "object_indexes": [0, 55983], "texture_hashes": {"0": {"Diffuse": "4e8f9778", "LightMap": "035f0719"}, "55983": {"Diffuse": "4e8f9778", "LightMap": "035f0719"}}}
        }
    },
    "Yukong": {
        "1.3": {
            "Hair": {"draw_vb": ["0ea98fa3"], "position_vb": ["96478ccb"], "blend_vb": ["3219c61a"], "texcoord_vb": ["e1d9d86b"], "ib": ["aef31d8a"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "08d184a7", "LightMap": "11960703"}}},
            "Head": {"draw_vb": ["d8a2d73d"], "position_vb": ["1c4be428"], "blend_vb": ["e539f4ce"], "texcoord_vb": ["7dee48fa"], "ib": ["2bedba8e"], "object_indexes": [0, 10962], "texture_hashes": {"0": {"Diffuse": "b111f58e", "LightMap": "bb5905b2"}, "10962": {"Diffuse": "ed4ddd3c", "LightMap": "bb5905b2"}}},
            "Body": {"draw_vb": ["eeb20473"], "position_vb": ["5d45b813"], "blend_vb": ["347c7e72"], "texcoord_vb": ["1d185915"], "ib": ["1df9540b"], "object_indexes": [0, 60498], "texture_hashes": {"0": {"Diffuse": "b6457bdb", "LightMap": "896a066e"}, "60498": {"Diffuse": "b6457bdb", "LightMap": "052766cf"}}}
        },
        "1.6": {
            "Hair": {"draw_vb": ["0ea98fa3"], "position_vb": ["96478ccb"], "blend_vb": ["3219c61a"], "texcoord_vb": ["e1d9d86b"], "ib": ["aef31d8a"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "08d184a7", "LightMap": "11960703"}}},
            "Head": {"draw_vb": ["d8a2d73d"], "position_vb": ["1c4be428"], "blend_vb": ["e539f4ce"], "texcoord_vb": ["7dee48fa"], "ib": ["2bedba8e"], "object_indexes": [0, 10962], "texture_hashes": {"0": {"Diffuse": "b111f58e", "LightMap": "bb5905b2"}, "10962": {"Diffuse": "ed4ddd3c", "LightMap": "bb5905b2"}}},
            "Body": {"draw_vb": ["eeb20473"], "position_vb": ["5d45b813"], "blend_vb": ["347c7e72"], "texcoord_vb": ["1d185915"], "ib": ["1df9540b"], "object_indexes": [0, 60498], "texture_hashes": {"0": {"Diffuse": "b6457bdb", "LightMap": "052766cf"}, "60498": {"Diffuse": "b6457bdb", "LightMap": "052766cf"}}}
        },
        "2.0": {
            "Hair": {"draw_vb": ["0ea98fa3"], "position_vb": ["96478ccb"], "blend_vb": ["3219c61a"], "texcoord_vb": ["e1d9d86b"], "ib": ["aef31d8a"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "08d184a7", "LightMap": "11960703"}}},
            "Head": {"draw_vb": ["d8a2d73d"], "position_vb": ["1c4be428"], "blend_vb": ["e539f4ce"], "texcoord_vb": ["7dee48fa"], "ib": ["2bedba8e"], "object_indexes": [0, 10962], "texture_hashes": {"0": {"Diffuse": "b111f58e"}, "10962": {}}},
            "Body": {"draw_vb": ["eeb20473"], "position_vb": ["5d45b813"], "blend_vb": ["0d24ec87"], "texcoord_vb": ["e5e376b8"], "ib": ["28bbd4ae"], "object_indexes": [0, 55551, 60498], "texture_hashes": {"0": {"Diffuse": "b6457bdb", "LightMap": "052766cf"}, "55551": {"Diffuse": "b6457bdb"}, "60498": {"Diffuse": "b6457bdb", "LightMap": "052766cf"}}}
        }
    },
    "Acheron": {
        "2.0": {
            "Hair": {"draw_vb": ["18425cc1"], "position_vb": ["e775bf51"], "blend_vb": ["00acf153"], "texcoord_vb": ["f83652e0"], "ib": ["cb7fd896"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "ca948c6c", "LightMap": "15cacc23"}}},
            "HairTail": {"draw_vb": ["6b23c635"], "position_vb": ["567105bf"], "blend_vb": ["e4645cb9"], "texcoord_vb": ["559b1b5b"], "ib": ["5e7ca268"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "ca948c6c", "LightMap": "15cacc23"}}},
            "Head": {"draw_vb": ["008800e7"], "position_vb": ["896ef2ee"], "blend_vb": ["f8b9e830"], "texcoord_vb": ["54e6ba5c"], "ib": ["1319ca91"], "object_indexes": [0, 11484], "texture_hashes": {"0": {"Diffuse": "a82e9385"}, "11484": {}}},
            "Body": {"draw_vb": ["fd4f723c"], "position_vb": ["4eb8ce5c"], "blend_vb": ["d9811940"], "texcoord_vb": ["7a08a739"], "ib": ["bc4676ea"], "object_indexes": [0, 62232], "texture_hashes": {"0": {"Diffuse": "b2c64915", "LightMap": "594f9d6e"}, "62232": {"Diffuse": "b2c64915", "LightMap": "594f9d6e"}}}
        }
    },
    "Argenti": {
        "1.6": {
            "Hair": {"draw_vb": ["040c8f95"], "position_vb": ["3214c162"], "blend_vb": ["6f2967cb"], "texcoord_vb": ["5eede219"], "ib": ["179d17fe"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "d066d8b7", "LightMap": "4925c9dd"}}},
            "Head": {"draw_vb": ["0c349519"], "position_vb": ["13e52094"], "blend_vb": ["e0caccfa"], "texcoord_vb": ["831d6978"], "ib": ["2dc8bb9d"], "object_indexes": [0, 13251], "texture_hashes": {"0": {"Diffuse": "705196e4"}, "13251": {}}},
            "Body": {"draw_vb": ["9dc7d1aa"], "position_vb": ["2e306dca"], "blend_vb": ["3f920a7c"], "texcoord_vb": ["099cb678"], "ib": ["9de080b0"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "f94c8a7e", "LightMap": "98b6f3be"}}}
        },
        "2.0": {
            "Hair": {"draw_vb": ["040c8f95"], "position_vb": ["3214c162"], "blend_vb": ["6f2967cb"], "texcoord_vb": ["5eede219"], "ib": ["179d17fe"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "d066d8b7", "LightMap": "4925c9dd"}}},
            "Head": {"draw_vb": ["0c349519"], "position_vb": ["13e52094"], "blend_vb": ["e0caccfa"], "texcoord_vb": ["831d6978"], "ib": ["2dc8bb9d"], "object_indexes": [0, 13251], "texture_hashes": {"0": {"Diffuse": "705196e4"}, "13251": {}}},
            "Body": {"draw_vb": ["9dc7d1aa"], "position_vb": ["2e306dca"], "blend_vb": ["3f920a7c"], "texcoord_vb": ["18af7e1c"], "ib": ["7d57f432"], "object_indexes": [0, 58749], "texture_hashes": {"0": {"Diffuse": "f94c8a7e", "LightMap": "98b6f3be"}, "58749": {"Diffuse": "f94c8a7e", "LightMap": "98b6f3be"}}}
        }
    },
    "Aventurine": {
        "2.0": {
            "Hair": {"draw_vb": ["c4c588df"], "position_vb": ["015c8a86"], "blend_vb": ["f3f2b624"], "texcoord_vb": ["811fa2ca"], "ib": ["015f4887"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "7f4af1d5", "LightMap": "3bbbdfcc"}}},
            "Head": {"draw_vb": ["7df52768"], "position_vb": ["7897b0f7"], "blend_vb": ["d6703a6e"], "texcoord_vb": ["b281e41c"], "ib": ["def114e4"], "object_indexes": [0, 13956], "texture_hashes": {"0": {"Diffuse": "c484fc3a"}, "13956": {}}},
            "Body": {"draw_vb": ["a9bd2aa3"], "position_vb": ["1a4a96c3"], "blend_vb": ["db52a181"], "texcoord_vb": ["982bd8c4"], "ib": ["47afa256"], "object_indexes": [0, 52104, 61962], "texture_hashes": {"0": {"Diffuse": "53c4098f", "LightMap": "6c801b21"}, "52104": {"Diffuse": "53c4098f", "LightMap": "6c801b21"}, "61962": {"Diffuse": "53c4098f", "LightMap": "6c801b21"}}}
        }
    },
    "BlackSwan": {
        "2.0": {
            "Hair": {"draw_vb": ["dda5d076"], "position_vb": ["dc153ce0"], "blend_vb": ["0d8672ce"], "texcoord_vb": ["b0d09ffe"], "ib": ["79cc4363"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "5d782765", "LightMap": "4013a662"}}},
            "Head": {"draw_vb": ["755e1d94"], "position_vb": ["33edc9b2"], "blend_vb": ["ede8abb0"], "texcoord_vb": ["fe5e60fd"], "ib": ["527318a2"], "object_indexes": [0, 11880], "texture_hashes": {"0": {"Diffuse": "057dfd1a"}, "11880": {}}},
            "Body": {"draw_vb": ["aa893f33"], "position_vb": ["197e8353", "10fb3cab"], "blend_vb": ["b4ec029d"], "texcoord_vb": ["96f25869"], "ib": ["b194833e"], "object_indexes": [0, 54042], "texture_hashes": {"0": {"Diffuse": "4ce38332", "LightMap": "5527e772", "StockingMap": "028b385d"}, "54042": {"Diffuse": "4ce38332", "LightMap": "5527e772", "StockingMap": "028b385d"}}}
        }
    },
    "Firefly": {
        "2.0": {
            "Hair": {"draw_vb": ["17f203db"], "position_vb": ["d0ebca93"], "blend_vb": ["7981904e"], "texcoord_vb": ["8dc9601d"], "ib": ["a27cca81"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "81984c7b", "LightMap": "2cc928b2"}}},
            "Head": {"draw_vb": ["3c61efc2"], "position_vb": ["60fa9067"], "blend_vb": ["b5ca90ce"], "texcoord_vb": ["fb1fe27b"], "ib": ["bd7cea98"], "object_indexes": [0, 12468], "texture_hashes": {"0": {"Diffuse": "9966e83e"}, "12468": {}}},
            "Body": {"draw_vb": ["8330592e"], "position_vb": ["30c7e54e"], "blend_vb": ["4c318da2"], "texcoord_vb": ["274d9c39"], "ib": ["977bcde9"], "object_indexes": [0, 32976, 66429], "texture_hashes": {"0": {"Diffuse": "b5be8f4f", "LightMap": "04ea14b2"}, "32976": {"Diffuse": "b5be8f4f", "LightMap": "04ea14b2"}, "66429": {"Diffuse": "b5be8f4f", "LightMap": "04ea14b2"}}}
        }
    },
    "Gallagher": {
        "2.0": {
            "Hair": {"draw_vb": ["3464c771"], "position_vb": ["857cacdd"], "blend_vb": ["e71c2467"], "texcoord_vb": ["ebad11f6"], "ib": ["cd5de30c"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "8590504d", "LightMap": "69d380ac"}}},
            "Head": {"draw_vb": ["a80cb594"], "position_vb": ["fa699bb5"], "blend_vb": ["836181ad"], "texcoord_vb": ["96f793ac"], "ib": ["7763eadf"], "object_indexes": [0, 12102], "texture_hashes": {"0": {"Diffuse": "6c2c7e1c"}, "12102": {}}},
            "Body": {"draw_vb": ["aca64252"], "position_vb": ["1f51fe32"], "blend_vb": ["763caf8b"], "texcoord_vb": ["edec1907"], "ib": ["cef77c91"], "object_indexes": [0, 47490], "texture_hashes": {"0": {"Diffuse": "4902ec09", "LightMap": "851877a3"}, "47490": {"Diffuse": "4902ec09", "LightMap": "851877a3"}}}
        }
    },
    "Misha": {
        "2.0": {
            "Hair": {"draw_vb": ["c49badcb"], "position_vb": ["4b221f10"], "blend_vb": ["532230d3"], "texcoord_vb": ["9980f41b"], "ib": ["66e3518a"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "028905ee", "LightMap": "8e793185"}}},
            "Head": {"draw_vb": ["56ce3fd0"], "position_vb": ["0f570849"], "blend_vb": ["999dff73"], "texcoord_vb": ["8aa3d867"], "ib": ["972ab7a1"], "object_indexes": [0, 11724], "texture_hashes": {"0": {"Diffuse": "958056b6"}, "11724": {}}},
            "Body": {"draw_vb": ["6652bfc8"], "position_vb": ["d5a503a8"], "blend_vb": ["7cbca09c"], "texcoord_vb": ["6454786c"], "ib": ["5ea19d76"], "object_indexes": [0, 44346], "texture_hashes": {"0": {"Diffuse": "157dc503", "LightMap": "429f63a8"}, "44346": {"Diffuse": "157dc503", "LightMap": "429f63a8"}}}
        }
    },
    "Robin": {
        "2.0": {
            "Hair": {"draw_vb": ["f895c099"], "position_vb": ["c3453283"], "blend_vb": ["e26b0560"], "texcoord_vb": ["d8f72117"], "ib": ["cbef0641"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "490e6507", "LightMap": "63aafaed"}}},
            "Head": {"draw_vb": ["3e3a2a8a"], "position_vb": ["4eb1753f"], "blend_vb": ["08203d32"], "texcoord_vb": ["b4bc9414"], "ib": ["ac1267e4"], "object_indexes": [0, 14136], "texture_hashes": {"0": {"Diffuse": "07fd3ce1"}, "14136": {}}},
            "Body": {"draw_vb": ["042cc0fc"], "position_vb": ["b7db7c9c"], "blend_vb": ["9f8140fa"], "texcoord_vb": ["12c818d6"], "ib": ["a42ac8c5"], "object_indexes": [0, 44811], "texture_hashes": {"0": {"Diffuse": "312e2c95", "LightMap": "4c249936"}, "44811": {"Diffuse": "312e2c95", "LightMap": "4c249936"}}}
        }
    },
    "Sam": {
        "2.0": {
            "": {"draw_vb": ["6f49347e"], "position_vb": ["dcbe881e"], "blend_vb": ["d254e3e6"], "texcoord_vb": ["1a5dbb23"], "ib": ["70071693"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "e2530ef1", "LightMap": "0ca9dfe2"}}}
        }
    },
    "Sparkle": {
        "2.0": {
            "Hair": {"draw_vb": ["2ffc74a7"], "position_vb": ["5b9af3ba"], "blend_vb": ["4e477254"], "texcoord_vb": ["660a2d38"], "ib": ["10ee0ac5"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "1d7ed602", "LightMap": "07b2e4b7"}}},
            "Head": {"draw_vb": ["b2bc717f"], "position_vb": ["c2cce86e"], "blend_vb": ["4873b590"], "texcoord_vb": ["ba665bec"], "ib": ["d569b4d9"], "object_indexes": [0, 12552], "texture_hashes": {"0": {"Diffuse": "6594fbb2"}, "12552": {}}},
            "Body": {"draw_vb": ["c22dc904"], "position_vb": ["71da7564"], "blend_vb": ["3820dbd1"], "texcoord_vb": ["28788045"], "ib": ["74660eca"], "object_indexes": [0, 67665, 79635], "texture_hashes": {"0": {"Diffuse": "3c22971b", "LightMap": "a4974a51"}, "67665": {"Diffuse": "3c22971b", "LightMap": "a4974a51"}, "79635": {"Diffuse": "3c22971b", "LightMap": "a4974a51"}}}
        }
    },
    "Sunday": {
        "2.0": {
            "Hair": {"draw_vb": ["4342e04e"], "position_vb": ["d6ded331"], "blend_vb": ["947f1a00"], "texcoord_vb": ["6e53aae0"], "ib": ["8baf1f8c"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "252dec51", "LightMap": "8054e8f5"}}},
            "Head": {"draw_vb": ["f5137a3d"], "position_vb": ["724c9e96"], "blend_vb": ["bc1e3f68"], "texcoord_vb": ["b8243655"], "ib": ["126c99c5"], "object_indexes": [0, 14016], "texture_hashes": {"0": {"Diffuse": "57031d6f"}, "14016": {}}},
            "Body": {"draw_vb": ["8bb5eac2"], "position_vb": ["384256a2"], "blend_vb": ["05ac0797"], "texcoord_vb": ["26bc1c5a"], "ib": ["6ad7c553"], "object_indexes": [0, 42354], "texture_hashes": {"0": {"Diffuse": "d1fa9fc6", "LightMap": "a4c6a57a"}, "42354": {"Diffuse": "d1fa9fc6", "LightMap": "a4c6a57a"}}}
        }
    },
    "TrailblazerBoyDestruction": {
        "1.6": {
            "Hair": {"draw_vb": ["3437de1d"], "position_vb": ["870564f1"], "blend_vb": ["6786de68"], "texcoord_vb": ["3fc38f8a"], "ib": ["c74d60d8"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "7de7f0c0", "LightMap": "c17e8830"}}},
            "Head": {"draw_vb": ["5df1352e"], "position_vb": ["d667a346"], "blend_vb": ["abdc67e6"], "texcoord_vb": ["9108c1f1"], "ib": ["c1004613"], "object_indexes": [0, 13716], "texture_hashes": {"0": {"Diffuse": "b193e6d8"}, "13716": {}}},
            "Body": {"draw_vb": ["91022b8f"], "position_vb": ["22f597ef"], "blend_vb": ["f00b031a"], "texcoord_vb": ["97c34928"], "ib": ["e3ffef9a"], "object_indexes": [0, 38178], "texture_hashes": {"0": {"Diffuse": "28d09106", "LightMap": "0fe66c92"}, "38178": {"Diffuse": "28d09106", "LightMap": "0fe66c92"}}}
        },
        "2.0": {
            "Hair": {"draw_vb": ["3437de1d"], "position_vb": ["870564f1"], "blend_vb": ["6786de68"], "texcoord_vb": ["3fc38f8a"], "ib": ["c74d60d8"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "7de7f0c0", "LightMap": "c17e8830"}}},
            "Head": {"draw_vb": ["5df1352e"], "position_vb": ["d667a346"], "blend_vb": ["abdc67e6"], "texcoord_vb": ["9108c1f1"], "ib": ["c1004613"], "object_indexes": [0, 13716], "texture_hashes": {"0": {"Diffuse": "b193e6d8"}, "13716": {}}},
            "Body": {"draw_vb": ["91022b8f"], "position_vb": ["22f597ef"], "blend_vb": ["f00b031a"], "texcoord_vb": ["97c34928"], "ib": ["e3ffef9a"], "object_indexes": [0, 38178], "texture_hashes": {"0": {"Diffuse": "28d09106", "LightMap": "0fe66c92"}, "38178": {"Diffuse": "28d09106", "LightMap": "0fe66c92"}}}
        }
    },
    "TrailblazerBoyPreservation": {
        "1.6": {
            "Hair": {"draw_vb": ["3437de1d"], "position_vb": ["870564f1"], "blend_vb": ["6786de68"], "texcoord_vb": ["3fc38f8a"], "ib": ["c74d60d8"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "7de7f0c0", "LightMap": "c17e8830"}}},
            "Head": {"draw_vb": ["5df1352e"], "position_vb": ["d667a346"], "blend_vb": ["abdc67e6"], "texcoord_vb": ["9108c1f1"], "ib": ["c1004613"], "object_indexes": [0, 13716], "texture_hashes": {"0": {"Diffuse": "b193e6d8"}, "13716": {}}},
            "Body": {"draw_vb": ["91022b8f"], "position_vb": ["22f597ef"], "blend_vb": ["9e7ca423"], "texcoord_vb": ["44da446d"], "ib": ["a270e292"], "object_indexes": [0, 37674], "texture_hashes": {"0": {"Diffuse": "28d09106", "LightMap": "0fe66c92"}, "37674": {"Diffuse": "28d09106", "LightMap": "0fe66c92"}}}
        },
        "2.0": {
            "Hair": {"draw_vb": ["3437de1d"], "position_vb": ["870564f1"], "blend_vb": ["6786de68"], "texcoord_vb": ["3fc38f8a"], "ib": ["c74d60d8"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "7de7f0c0", "LightMap": "c17e8830"}}},
            "Head": {"draw_vb": ["5df1352e"], "position_vb": ["d667a346"], "blend_vb": ["abdc67e6"], "texcoord_vb": ["9108c1f1"], "ib": ["c1004613"], "object_indexes": [0, 13716], "texture_hashes": {"0": {"Diffuse": "b193e6d8"}, "13716": {}}},
            "Body": {"draw_vb": ["91022b8f"], "position_vb": ["22f597ef"], "blend_vb": ["9e7ca423"], "texcoord_vb": ["44da446d"], "ib": ["a270e292"], "object_indexes": [0, 37674], "texture_hashes": {"0": {"Diffuse": "28d09106", "LightMap": "0fe66c92"}, "37674": {"Diffuse": "28d09106", "LightMap": "0fe66c92"}}}
        }
    },
    "TrailblazerGirlDestruction": {
        "1.6": {
            "Hair": {"draw_vb": ["1a415a73"], "position_vb": ["938b9c8f"], "blend_vb": ["04a9fa84"], "texcoord_vb": ["8680469b"], "ib": ["2d9adf2d"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "fdb54553", "LightMap": "ef5586c1"}}},
            "Head": {"draw_vb": ["9368f26c"], "position_vb": ["00658faa"], "blend_vb": ["45a18e05"], "texcoord_vb": ["6d41cf70"], "ib": ["b6a70a49"], "object_indexes": [0, 12636], "texture_hashes": {"0": {"Diffuse": "1c0a8ff8"}, "12636": {}}},
            "Body": {"draw_vb": ["1a415a73"], "position_vb": ["6949f854"], "blend_vb": ["97b058a3"], "texcoord_vb": ["a68ffeb1"], "ib": ["174a08d4"], "object_indexes": [0, 32967], "texture_hashes": {"0": {"Diffuse": "a19a8d2c", "LightMap": "5d15eefe"}, "32967": {"Diffuse": "a19a8d2c", "LightMap": "5d15eefe"}}}
        },
        "2.0": {
            "Hair": {"draw_vb": ["1a415a73"], "position_vb": ["938b9c8f"], "blend_vb": ["04a9fa84"], "texcoord_vb": ["8680469b"], "ib": ["2d9adf2d"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "fdb54553", "LightMap": "ef5586c1"}}},
            "Head": {"draw_vb": ["9368f26c"], "position_vb": ["00658faa"], "blend_vb": ["45a18e05"], "texcoord_vb": ["6d41cf70"], "ib": ["b6a70a49"], "object_indexes": [0, 12636], "texture_hashes": {"0": {"Diffuse": "1c0a8ff8"}, "12636": {}}},
            "Body": {"draw_vb": ["dabe4434"], "position_vb": ["6949f854"], "blend_vb": ["97b058a3"], "texcoord_vb": ["a68ffeb1"], "ib": ["174a08d4"], "object_indexes": [0, 32967], "texture_hashes": {"0": {"Diffuse": "a19a8d2c", "LightMap": "5d15eefe"}, "32967": {"Diffuse": "a19a8d2c", "LightMap": "5d15eefe"}}}
        }
    },
    "TrailblazerGirlPreservation": {
        "1.6": {
            "Hair": {"draw_vb": ["1a415a73"], "position_vb": ["938b9c8f"], "blend_vb": ["04a9fa84"], "texcoord_vb": ["8680469b"], "ib": ["2d9adf2d"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "fdb54553", "LightMap": "ef5586c1"}}},
            "Head": {"draw_vb": ["9368f26c"], "position_vb": ["00658faa"], "blend_vb": ["45a18e05"], "texcoord_vb": ["6d41cf70"], "ib": ["b6a70a49"], "object_indexes": [0, 12636], "texture_hashes": {"0": {"Diffuse": "1c0a8ff8"}, "12636": {}}},
            "Body": {"draw_vb": ["dabe4434"], "position_vb": ["6949f854"], "blend_vb": ["51f8a8af"], "texcoord_vb": ["2dcd5dc0"], "ib": ["e0d86dc8"], "object_indexes": [0, 33081], "texture_hashes": {"0": {"Diffuse": "a19a8d2c", "LightMap": "5d15eefe"}, "33081": {"Diffuse": "a19a8d2c", "LightMap": "5d15eefe"}}}
        },
        "2.0": {
            "Hair": {"draw_vb": ["1a415a73"], "position_vb": ["938b9c8f"], "blend_vb": ["04a9fa84"], "texcoord_vb": ["8680469b"], "ib": ["2d9adf2d"], "object_indexes": [0], "texture_hashes": {"0": {"Diffuse": "fdb54553", "LightMap": "ef5586c1"}}},
            "Head": {"draw_vb": ["9368f26c"], "position_vb": ["00658faa"], "blend_vb": ["45a18e05"], "texcoord_vb": ["6d41cf70"], "ib": ["b6a70a49"], "object_indexes": [0, 12636], "texture_hashes": {"0": {"Diffuse": "1c0a8ff8"}, "12636": {}}},
            "Body": {"draw_vb": ["dabe4434"], "position_vb": ["6949f854"], "blend_vb": ["51f8a8af"], "texcoord_vb": ["2dcd5dc0"], "ib": ["e0d86dc8"], "object_indexes": [0, 33081], "texture_hashes": {"0": {"Diffuse": "a19a8d2c", "LightMap": "5d15eefe"}, "33081": {"Diffuse": "a19a8d2c", "LightMap": "5d15eefe"}}}
        }
    }
}


if __name__ == '__main__':
    main()
