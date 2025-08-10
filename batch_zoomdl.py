import os
import re
import shutil

# Path to your downloads folder
downloads_folder = os.path.expanduser("~/Downloads")

# Regex to match the Zoom Cloud recording ID
pattern = re.compile(r"(GMT\d{8}-\d{6})")

# Dictionary to store ID -> list of files
recordings = {}

# Scan for matching files
for filename in os.listdir(downloads_folder):
    match = pattern.search(filename)
    if match:
        rec_id = match.group(1)
        recordings.setdefault(rec_id, []).append(filename)

# Sort the recording IDs for consistent numbering
sorted_ids = sorted(recordings.keys())

# Create folders and move files
for idx, rec_id in enumerate(sorted_ids, start=int(input("Enter number of earliest interview: "))):
    folder_name = f"{idx:02d}"  # leading zero
    folder_path = os.path.join(downloads_folder, folder_name)
    os.makedirs(folder_path, exist_ok=True)
    
    for file in recordings[rec_id]:
        src = os.path.join(downloads_folder, file)
        dest = os.path.join(folder_path, file)
        shutil.move(src, dest)
        print(f"Moved {file} -> {folder_name}")

print("All files organized.")
