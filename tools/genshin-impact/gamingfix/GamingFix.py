#Author: Gustav0
# To use this script, the texconv.exe is required: https://github.com/microsoft/DirectXTex/releases/tag/jun2024
# Just follow the tutorial in the video. If the mod is not updated to 4.4, please use the 4.8 fix first.

import os
import cv2
import numpy as np
import shutil
import subprocess
import time
import argparse
import sys

def get_texconv_path():
    if getattr(sys, 'frozen', False):
        # If the application is run as a bundle, the PyInstaller bootloader
        # extends the sys module by a flag frozen=True and sets the app 
        # path into variable _MEIPASS'.
        application_path = sys._MEIPASS
    else:
        application_path = os.path.dirname(os.path.abspath(__file__))
    
    return os.path.join(application_path, 'texconv.exe')

def replace_old_hashes(root_dir):
    old_vs_new = {
        # Gaming 
        'cd9b5130': '1f9a91f4',   # blend
        'd4d3dc37': '47efcb75',   # blend
        '0d198dee': 'f6040d81',   # blend
    }

    for subdir, _, files in os.walk(root_dir):
        for file in files:
            if file.lower() != 'desktop.ini' and file.endswith('.ini'):
                ini_path = os.path.join(subdir, file)
                print(f"Processing file: {file}")  
                
                with open(ini_path, 'r', encoding='utf-8') as f:
                    content = f.read()

                hash_updated = False
                for old_hash, new_hash in old_vs_new.items():
                    if old_hash in content:
                        content = content.replace(old_hash, new_hash)
                        hash_updated = True

                if hash_updated:
                    with open(ini_path, 'w', encoding='utf-8') as f:
                        f.write(content)
                    print(f'[INFO] Updated hashes in {file}')
                else:
                    print(f'No hash updates needed in {file}')  

def modify_ini_files(root_dir, nobackup):
    gaming_check = {"1f9a91f4", "968dba13", "b5eb19b6"}
    hoodup_check = {"ca79440c", "5ff86b56"}
    hooddown_check = {"6cb43453", "a3168df8"}

    for subdir, _, files in os.walk(root_dir):
        for file in files:
            if file.lower() != 'desktop.ini' and file.endswith('.ini'):
                ini_path = os.path.join(subdir, file)
                with open(ini_path, 'r', encoding='utf-8') as f:
                    lines = f.readlines()

                if any(';updated 4.8 gaming' in line for line in lines):
                    print(f'\t[INFO] Skipping already updated file: {file}')
                    continue

                if all(any(check in line for line in lines) for check in gaming_check) or \
                   all(any(check in line for line in lines) for check in hoodup_check) or \
                   all(any(check in line for line in lines) for check in hooddown_check):
                    print(f'[INFO] Processing {file}')
                    modified_lines = []
                    for line in lines:
                        if 'ps-t2' in line:
                            modified_line = line.replace('ps-t2', 'ps-t3')
                            modified_lines.append(modified_line)
                        elif 'ps-t1' in line:
                            modified_line = line.replace('ps-t1', 'ps-t2')
                            modified_lines.append(modified_line)
                        else:
                            modified_lines.append(line)

                        if 'ps-t0' in line and "NormalMap" in line:
                            indent = line[:len(line) - len(line.lstrip())]
                            modified_lines.append(f'{indent}ps-t1 = null\n')

                    modified_lines.append('\n;updated 4.8 gaming\n')

                    if not nobackup:
                        backup_path = ini_path + '.bak'
                        shutil.copyfile(ini_path, backup_path)
                        print(f'\t[INFO] Backup created: {file}.bak')

                    with open(ini_path, 'w', encoding='utf-8') as f:
                        f.writelines(modified_lines)
                    print(f'\t[INFO] File saved: {file}')

                    process_normalmap_files(subdir, target_rgb, nobackup, file)

def process_normalmap_files(directory, target_rgb, nobackup, ini_filename):
    for file in os.listdir(directory):
        if 'NormalMap' in file and file.endswith('.dds'):
            image_path = os.path.join(directory, file)
            if os.path.isfile(image_path):
                png_image_path = os.path.join(directory, file.replace('.dds', '.png'))
                process_image(image_path, png_image_path, target_rgb, ini_filename)
            else:
                print(f'\t[WARNING] {file} Not Found.')

def process_image(image_path, png_image_path, target_rgb, ini_filename):
    if os.path.isfile(image_path):
        if convert_to_png(image_path, png_image_path, ini_filename):
            print(f'\t[INFO] [{ini_filename}] Processing image: {os.path.basename(png_image_path)}')
            adjust_image_to_target_rgb(png_image_path, target_rgb, png_image_path)
            
            os.remove(image_path)
            print(f'\t[INFO] [{ini_filename}] Deleted original DDS file: {os.path.basename(image_path)}')
            
            if convert_to_bc7(png_image_path, image_path, ini_filename):
                os.remove(png_image_path)
            else:
                print(f'\t[ERROR] [{ini_filename}] Failed to convert {os.path.basename(png_image_path)} back to BC7 Linear')
        else:
            print(f'\t[ERROR] [{ini_filename}] Failed to convert {os.path.basename(image_path)} to PNG')
    else:
        print(f'\t[ERROR] [{ini_filename}] NormalMap {os.path.basename(image_path)} not found.')

def convert_to_png(input_path, output_path, ini_filename):
    try:
        texconv_path = get_texconv_path()
        command = f'"{texconv_path}" -ft PNG -o "{os.path.dirname(output_path)}" "{input_path}"'
        process = subprocess.Popen(command, shell=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        stdout, stderr = process.communicate()
        if process.returncode == 0:
            print(f'\t[INFO] [{ini_filename}] Converted {os.path.basename(input_path)} to PNG')
            return True
        else:
            print(f'\t[ERROR] [{ini_filename}] Error converting {os.path.basename(input_path)} to PNG: {stderr.decode()}')
            return False
    except Exception as e:
        print(f'\t[ERROR] [{ini_filename}] Error converting {os.path.basename(input_path)} to PNG: {str(e)}')
        return False

def convert_to_bc7(input_path, output_path, ini_filename):
    try:
        texconv_path = get_texconv_path()
        command = f'"{texconv_path}" -y -f BC7_UNORM -o "{os.path.dirname(output_path)}" "{input_path}"'
        process = subprocess.Popen(command, shell=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        stdout, stderr = process.communicate()
        
        if process.returncode == 0:
            print(f'\t[INFO] [{ini_filename}] Converted {os.path.basename(input_path)} back to BC7 Linear')
            return True
        else:
            print(f'\t[ERROR] [{ini_filename}] Error converting {os.path.basename(input_path)} to BC7 Linear: {stderr.decode()}')
            return False
    except Exception as e:
        print(f'\t[ERROR] [{ini_filename}] Error converting {os.path.basename(input_path)} to BC7 Linear: {str(e)}')
        return False


def adjust_image_to_target_rgb(image_path, target_rgb, output_path):
    image = cv2.imread(image_path)
    if image is None:
        print(f'\t[ERROR] Image not loaded correctly: {os.path.basename(image_path)}')
        return
    
    hsv_image = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
    h_mean, s_mean, v_mean = np.mean(hsv_image[:, :, 0]), np.mean(hsv_image[:, :, 1]), np.mean(hsv_image[:, :, 2])
    
    target_hsv = cv2.cvtColor(np.uint8([[target_rgb]]), cv2.COLOR_RGB2HSV)[0][0]
    target_h, target_s, target_v = target_hsv
    
    h_adjustment = target_h - h_mean
    s_adjustment = target_s / s_mean
    v_adjustment = target_v / v_mean
    
    hsv_image[:, :, 0] = (hsv_image[:, :, 0] + h_adjustment) % 180
    hsv_image[:, :, 1] = np.clip(hsv_image[:, :, 1] * s_adjustment, 0, 255)
    hsv_image[:, :, 2] = np.clip(hsv_image[:, :, 2] * v_adjustment, 0, 255)
    
    adjusted_image = cv2.cvtColor(hsv_image, cv2.COLOR_HSV2BGR)
    
    cv2.imwrite(output_path, adjusted_image)
    print(f'\t[INFO] Image adjustment completed and saved: {os.path.basename(output_path)}')

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description="Process INI files and adjust NormalMap images.")
    parser.add_argument('--nobackup', action='store_true', help="Skip creating backup files for NormalMaps")
    args = parser.parse_args()

    start_time = time.time()  

    target_rgb = (128, 98, 128)
    root_dir = os.getcwd()
    print(f'Starting processing in {root_dir}')
    replace_old_hashes(root_dir) 
    modify_ini_files(root_dir, args.nobackup)
    
    end_time = time.time()  
    elapsed_time = end_time - start_time
    print(f'Processing completed in {elapsed_time:.2f} seconds')

    input()
