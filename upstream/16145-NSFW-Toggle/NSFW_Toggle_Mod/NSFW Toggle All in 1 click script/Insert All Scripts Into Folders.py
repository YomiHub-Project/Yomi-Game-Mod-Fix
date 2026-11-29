import os
import shutil

scripts_folder = "Scripts"

# List all files in the script directory
scripts = os.listdir(scripts_folder)
print(f"Scripts: {scripts}")

# Iterate all folders in the script directory ignoring the scripts_folder
for folder in os.listdir('.'):
  if scripts_folder in folder or not os.path.isdir(folder):
    continue
  
  # Copy all scripts into the folder
  for script in scripts:
    shutil.copyfile(f"{scripts_folder}/{script}", f"{folder}/{script}")
    print(f"Copying {script} into {folder}")
