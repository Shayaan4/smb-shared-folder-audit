import os
import time

folder_to_watch = r'C:\Users\laiba\OneDrive\Desktop\smb-shared-folder'


previous_files = set(os.listdir(folder_to_watch))

print(f"[INFO] Monitoring folder: {folder_to_watch}")

while True:
    time.sleep(2)  
    current_files = set(os.listdir(folder_to_watch))
    
    
    new_files = current_files - previous_files
    for file in new_files:
        print(f"[ADDED] {file}")
    
   
    deleted_files = previous_files - current_files
    for file in deleted_files:
        print(f"[REMOVED] {file}")
    
    previous_files = current_files
