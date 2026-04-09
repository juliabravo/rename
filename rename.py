#!/usr/bin/env python3
import os
import re
import sys

if len(sys.argv) != 2:
    print('usage: python rename.py "<folder_path>"')
    sys.exit(1)

folder_path = sys.argv[1] if len(sys.argv) > 1 else "."

if not os.path.isdir(folder_path):
    print(f"Error: folder invalid: {folder_path}")
    sys.exit(1)

pattern = re.compile(r'(\d+)(?=\.[^.]+$)')

for filename in os.listdir(folder_path):
    old_path = os.path.join(folder_path, filename)

    if not os.path.isfile(old_path):
        continue

    match = pattern.search(filename)
    if not match:
        print(f"skip (no frame number found: {filename})")
        continue

    frame_number = match.group(1)
    _, ext = os.path.splitext(filename)

    new_name = f"FRAME-{frame_number}{ext}"
    new_path = os.path.join(folder_path, new_name)

    print(f"{filename} -> {new_name}")  # test
    os.rename(old_path, new_path) 
