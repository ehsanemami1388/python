import os 
from pathlib import Path
import json
def get_file_info(file_path):
    try:
        info = os.stat(file_path)
        return info
    except(OSError):
        print(f"Access Error: {file_path}")
        return None
def handle_error(error):
    print(f"Directory Access Error: {error}")

def file_inventory(folder_path):

    if not os.path.exists(folder_path):
        return("Path does not exist")
    if not os.path.isdir(folder_path):
        return("Path is not a directory")
    root_folder=os.path.basename(folder_path)
   
    inventory = {
        "root_folder":root_folder,
        "total_files":0,
        "extensions":{},
        "files":[]
    }
    
    for root,dirs,files2 in os.walk(folder_path,onerror=handle_error):
        for file in files2:
            newpath=os.path.join(root,file)
            npath= os.path.relpath(newpath,folder_path)
            info = get_file_info(newpath)
            if info is None:
                continue
            files = {
            "name":"",
            "path":"",
            "extension":"",
            "size":0,
            "modified":""
            }
            
            
            check = Path(file)
            inventory["total_files"]+=1
            extension = check.suffix.lower()
            if extension in inventory["extensions"]:
                inventory["extensions"][f"{extension}"]+=1
            else:
                inventory["extensions"][f"{extension}"]=1
            files["extension"]=extension
            files["name"]=file
            files["path"]=npath
            files["size"] = info.st_size
            files["modified"] = info.st_mtime
            inventory["files"].append(files)
    with open("inventory_report.json","w") as file:
        json.dump(inventory,file,indent=4)
    return(inventory)

x = input("write a path: ")
print(file_inventory(x))

            
                

            