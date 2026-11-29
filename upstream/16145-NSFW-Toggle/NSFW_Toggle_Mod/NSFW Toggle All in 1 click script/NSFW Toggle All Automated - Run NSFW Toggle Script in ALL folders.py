import os

scripts_folder = "Scripts"
script_name = "nsfw_toggle.py"
config_file = "NSFW_Toggle_config.json"

# Iterate all folders
for folder in os.listdir('.'):
  if scripts_folder in folder or not os.path.isdir(folder):
    continue
  
  # Run script with -r {folder} to run in this folder and
  # -y to confirm all automatically
  script_args = f"-r {folder} -c {config_file} -y"
  command = f"py {scripts_folder}/{script_name} {script_args}"
  print(f"Running script: {command}")
  os.system(command)

input("Done! Press Enter to exit...")