# Author: SilentNightSound#7430
# Converts mods from pre-4.1 to 4.1+
# Currently only has data for player characters, will update with NPCs/weapons later (or can add it manually yourself)

# Huge thank you to Nurarihyon for the update that fixes mods made with GIMI plugin v5 and earlier
# Huge thank you to Cybertron, {EF} Donát, Zlevir, LeoMods and vp000 for collecting the hashes!

import os
import sys
import argparse
import shutil
import json
import re

def main():

    old_hashes = oldvsnew.keys()
    postionhashes = DetermineCharacterBasedOnPositionHash.keys()

    print("Searching for ini files")
    for root, dirs, files in os.walk("."):
        ini_files = [file for file in files if os.path.splitext(file)[1] == ".ini" and "desktop" not in file.lower() and "ntuser" not in file.lower() and "DISABLED_Backup" not in file]
        for ini_file in ini_files:
            print(f"Found: {root} {ini_file}")

            try:
                with open (os.path.join(root, ini_file), "r+", encoding="utf-8") as f:
                    data = f.read()
                    matching = [x for x in old_hashes if x in data]
                    if len(matching) != 1:
                        print("\tCharacter not recognized, skipping")
                        continue
                    matching = matching[0]
                    if matching in oldvsnew and oldvsnew[matching] not in data:
                        print("\tUpdating ini for 4.1")
                        with open(os.path.join(root, "DISABLED_Backup"+os.splitext(ini_file)[0]+".txt"), "w", encoding="utf-8") as g:
                            g.write(data)
                        data += f"\n\n; 4.1 Character Fix \n[TextureOverride41FixVertexLimitRaise]\nhash = {oldvsnew[matching]}"
                    elif matching in DetermineCharacterBasedOnPositionHash and DetermineCharacterBasedOnPositionHash[
                        matching] not in data:
                        print("\tUpdating ini for 4.1")
                        with open(os.path.join(root, "DISABLED_Backup" + ini_file), "w", encoding="utf-8") as g:
                            g.write(data)
                        data += f"\n\n; 4.1 Character Fix \n[TextureOverride41FixVertexLimitRaise]\nhash = {
                        DetermineCharacterBasedOnPositionHash[matching]}"
                    else:
                        print("\tIni has already been updated")
                    f.seek(0)
                    f.write(data)
                    f.truncate()
            except:
                print("Unable to open, skipping")

    print("Update complete")
    input("Press enter to close window")

oldvsnew = {
    "e646f8d3": "6fa3d7f4",  # zhong
    "423e7a1d": "cbdb553a",  # yunjin
    "25fea501": "ac1b8a26",  # yoi
    "589fed34": "d17ac213",  # yelan
    "cf68b0bd": "468d9f9a",  # yao
    "a2305da8": "2bd5728f",  # yanfei
    "7eb264fd": "f7574bda",  # yae
    "1a3107d3": "93d428f4",  # xinyan
    "f9caefa2": "702fc085",  # xinqiu
    "e6f38080": "6f16afa7",  # xiao
    "94523bab": "1db7148c",  # XL
    "0d628859": "8487a77e",  # wanderrr
    "e9bf37f1": "605a18d6",  # wandererhat
    "5c8b4993": "d56e66b4",  # venit
    "0d8adebb": "846ff19c",  # travgirl
    "609d4578": "e9786a5f",  # travboy
    "57897152": "de6c5e75",  # tighnari
    "33c2fa53": "ba27d574",  # Thoma
    "fc07e82b": "75e2c70c",  # succ
    "f82b93f8": "71cebcdf",  # kuki
    "fde191d7": "7404bef0",  # shenhe
    "f3be854a": "7a5baa6d",  # sayu
    "f3d4a01a": "7a318f3d",  # RosariaCN
    "9e1868d9": "17fd47fe",  # Rosaria
    "3503373e": "bce61819",  # razor
    "a05e7bec": "29bb54cb",  # raiden
    "1c88b789": "956d98ae",  # qiqi
    "57128011": "def7af36",  # noelle
    "10de9c78": "993bb35f",  # ningskin
    "e4fc5902": "6d197625",  # ningguang
    "2f95abf6": "a67084d1",  # nilou
    "67d2cdf0": "ee37e2d7",  # nahida
    "41f18240": "c814ad67",  # monaCN
    "00741928": "8991360f",  # mona
    "14be9ad8": "9d5bb5ff",  # mika
    "bb7a73b6": "329f5c91",  # lynette
    "362fb2b3": "bfca9d94",  # lisastudent
    "6f4a034a": "e6af2c6d",  # lisa
    "ad28f613": "24cdd934",  # layla
    "4320e589": "cac5caae",  # Sara
    "8747eaa2": "0ea2c585",  # Albedo
    "70f00d36": "f9152211",  # Alhaitham
    "53eff008":"4062dbe7",# aloy
    "870a7499": "0eef5bbe",  # Amber
    "da0adf2f": "53eff008",  # AmberCN
    "14c9337a": "9d2c1c5d",  # Ayaka
    "bf198f17": "36fca030",  # Ayato
    "b1729bce":"3897b4e9",# Baizhu
    "f41c47cf": "7df968e8",  # Barbara
    "60fcbabe": "e9199599",  # Barbara Summertime
    "927d46ca": "1b9869ed",  # Beidou
    "8b2a1582": "02cf3aa5",  # Bennet
    "d0d995f3": "593cbad4",  # Candace
    "796a33a2": "f08f1c85",  # Childe
    "a50e6bc8": "2ceb44ef",  # Chongyun
    "50e8816e": "d90dae49",  # Collei
    "fc54f147": "75b1de60",  # Cyno
    "1f2a9e86": "96cfb1a1",  # Dehya
    "56159d74": "dff0b253",  # Diluc
    "aeab733d": "105887c0",  # dilucskin
    "3d3acefa": "b4dfe1dd",  # Diona
    "0f07748b": "86e25bac",  # Dori
    "9bd0821b": "1235ad3c",  # Eula
    "5abe4c02": "d35b6325",  # Faruzan
    "3cc8f82b": "b52dd70c",  # Fischl skin
    "6c491d3b": "e5ac321c",  # Fischl
    "403b6be5":"7bf55145",# ferminet
    "721ca964": "fbf98643",  # Ganyu
    "1cbe5f20": "955b7007",  # Gorou
    "17f8cba1": "9e1de486",  # Heizou
    "60345291": "e9d17db6",  # HuTao
    "de4c81ac": "57a9ae8b",  # Itto
    "e6055135": "6fe07e12",  # Jean
    "2a29e333":"a3cccc14",# JeanCN
    "972d56ee":"1ec879c9",# JeanSea
    "4b0aa762": "c2ef8845",  # Kaeya
    "d155c95f": "58b0e678",  # Kazuha
    "4526145e": "ccc33b79",  # Kequing
    "efcc8769":"6629a84e",# KeqingOpulent
    "e656b9fd": "6fb396da",  # Kirara
    "52469e36": "dba3b111",  # Klee
    "ef23d42d": "66c6fb0a",  # Kokomi
    "0028d4d1": "89cdfbf6", # Paimon
    "f0f0f4a4": "7915db83", # Prototype Archaic
    "f35127aa": "7ab4088d", # Amenoma Kageuchi
    "e9bccdf0": "6059e2d7", # Thrilling Tales
    "0473f704": "8d96d823", # Wildsith
    "14b96eda": "9d5c41fd", # Rust
    "3e62e970": "b787c657", # Favonius Warbow
    "47feb048": "ce1b9f6f", # Sacrificial Bow
    "6b319e52": "e2d4b175", # Liloupar
    "11523170": "98b71e57", # Waverider
    "c605bcd4": "4fe093f3", # Teleport
    "3c8597b4": "b560b893", # Tubby (full upgrade)
    "3a0fd3a8": "b3eafc8f", # Common chest
    "e6cd858b": "6f28aaac", # Annihilation Specialist Mek
    "58f0252f": "d1150a08", # Arithmetic Enhancer Mek
    "02bcc081": "8b59efa6", # Construction Specialist Mek
    "3eb079af": "b7555688", # Eremite Desert Clearwater
    "f4abd771": "7d4ef856", # Eremite Galehunter HQ
    "5b28685e": "d2cd4779", # Eremite Loremaster HQ
    "9810aed3": "11f581f4", # Eremite Floral Ring Dancer HQ
    "29618597": "a084aab0", # Fatui Cryo Cicin Mage HQ
    "ee618640": "6784a967", # Fatui Electro Cicin Mage HQ
    "0d77d598": "8492fabf", # Frostarm Lawachurl
    "ec14ca18": "65f1e53f", # Thunderhelm Lawachurl
    "8edfcd7f": "073ae258", # Stonehide Lawachurl
    "e94f00aa": "60aa2f8d", # Mirror Maiden HQ
    "e19b42c7": "687e6de0", # Mirror Maiden
    "ab90a501": "22758a26", # Mitachurl
    "9c51f5f6": "15b4dad1", # Nimble Harvester Mek
    "83589493": "0abdbbb4", # Recon Log Mek
    "6926d7cd": "e0c3f8ea", # Rockfond
    "c2702a80": "4b9505a7", # Suppression Specialist Mek
}

DetermineCharacterBasedOnPositionHash = {
    "a75ba32e": "6fa3d7f4",  # zhong
    "221f052e": "cbdb553a",  # yunjin
    "65618289": "ac1b8a26",  # yoi
    "c58c76f9": "d17ac213",  # yelan
    "293449d6": "468d9f9a",  # yao
    "eb8b62d3": "2bd5728f",  # yanfei
    "3a7f71f5": "f7574bda",  # yae
    "b3d31859": "93d428f4",  # xinyan
    "25aed172": "702fc085",  # xinqiu
    "7f5ef8cc": "6f16afa7",  # xiao
    "9427917d": "1db7148c",  # XL
    "0110e1c7": "8487a77e",  # wanderrr
    "d74251a0": "605a18d6",  # wandererhat
    "635466ca": "d56e66b4",  # venit
    "8239be13": "846ff19c",  # travgirl
    "c77e380b": "e9786a5f",  # travboy
    "531187c9": "de6c5e75",  # tighnari
    "24ecd71a": "ba27d574",  # Thoma
    "b655c335": "75e2c70c",  # succ
    "7cfb62ea": "71cebcdf",  # kuki
    "e44b58b5": "7404bef0",  # shenhe
    "c70b7fce": "7a5baa6d",  # sayu
    "59a1f8b1": "7a318f3d",  # RosariaCN
    "748f40a5": "17fd47fe",  # Rosaria
    "a099b935": "bce61819",  # razor
    "e48c61f3": "29bb54cb",  # raiden
    "cad5bebb": "956d98ae",  # qiqi
    "d1384d15": "def7af36",  # noelle
    "db37b198": "993bb35f",  # ningskin
    "55b43e99": "6d197625",  # ningguang
    "b2acc1df": "a67084d1",  # nilou
    "37ef15ec": "ee37e2d7",  # nahida
    "ee5ed1dc": "c814ad67",  # monaCN
    "20d0bfab": "8991360f",  # mona
    "1876e82e": "9d5bb5ff",  # mika
    "98eb2db4": "329f5c91",  # lynette
    "37c70461": "bfca9d94",  # lisastudent
    "2a557add": "e6af2c6d",  # lisa
    "2656ccca": "24cdd934",  # layla
    "b82eaa26": "cac5caae",  # Sara
    "df65bb00": "0ea2c585",  # Albedo
    "3ef08385": "f9152211",  # Alhaitham
    "46de82f3": "4062dbe7",  # aloy
    "caddc4c6": "0eef5bbe",  # Amber
    "7f94e8da": "53eff008",  # AmberCN
    "0107925f": "9d2c1c5d",  # Ayaka
    "b473c856": "36fca030",  # Ayato
    "17baa562": "3897b4e9",  # Baizhu
    "85282151": "7df968e8",  # Barbara
    "8b9e7c22": "e9199599",  # Barbara Summertime
    "51197c51": "1b9869ed",  # Beidou
    "993d1661": "02cf3aa5",  # Bennet
    "9cee8711": "593cbad4",  # Candace
    "186eac84": "f08f1c85",  # Childe
    "c5a6d98e": "c11fcbde",  # Charlotte
    "489e3621": "2ceb44ef",  # Chongyun
    "348e58c4": "d90dae49",  # Collei
    "4cc92f60": "75b1de60",  # Cyno
    "9aeecbcb": "96cfb1a1",  # Dehya
    "6fdb0963": "dff0b253",  # Diluc
    "a2d909c8": "105887c0",  # dilucskin
    "e8083f19": "b4dfe1dd",  # Diona
    "2a2a63ab": "86e25bac",  # Dori
    "107ba6e7": "1235ad3c",  # Eula
    "6162188c": "d35b6325",  # Faruzan
    "8f473224": "b52dd70c",  # Fischl skin
    "9838aedf": "e5ac321c",  # Fischl
    "d2bfc751": "7bf55145",  # ferminet
    "a5169f1d": "fbf98643",  # Ganyu
    "3ce94cac": "955b7007",  # Gorou
    "51a75ba6": "9e1de486",  # Heizou
    "dd16576c": "e9d17db6",  # HuTao
    "3e61a41f": "57a9ae8b",  # Itto
    "191af650": "6fe07e12",  # Jean
    "93bb2522": "a3cccc14",  # JeanCN
    "16fef1eb": "1ec879c9",  # JeanSea
    "8a081f34": "c2ef8845",  # Kaeya
    "7c0c47b3": "58b0e678",  # Kazuha
    "3aaf3e94": "ccc33b79",  # Kequing
    "0d7e3cc5": "6629a84e",  # KeqingOpulent
    "cc833025": "6fb396da",  # Kirara
    "dcd74904": "dba3b111",  # Klee
    "dde4750a": "66c6fb0a",  # Kokomi
    "1f7f0600": "89cdfbf6",  # Paimon
    "694fe006": "77697a76",  # Katheryne,
    "b56fd424": "608a60e4",  # Kaveh
}


if __name__ == "__main__":
    main()
