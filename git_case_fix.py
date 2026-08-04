#!/usr/bin/env python3
import os, subprocess, sys, uuid
from pathlib import Path

def run(cmd):
    print("$ "+" ".join(cmd))
    subprocess.run(cmd, check=True)

# get git-tracked files
p = subprocess.run(["git","ls-files","-z"], check=True, stdout=subprocess.PIPE)
raw = p.stdout.decode('utf-8')
files = [f for f in raw.split('\0') if f]

mismatches = []
for f in files:
    parent = os.path.dirname(f) or '.'
    name = os.path.basename(f)
    try:
        entries = os.listdir(parent)
    except FileNotFoundError:
        # parent dir doesn't exist on FS (weird), skip
        continue
    match = None
    for e in entries:
        if e.lower() == name.lower() and e != name:
            match = e
            break
    if match:
        actual = os.path.join(parent, match).replace('\\','/')
        mismatches.append((f.replace('\\','/'), actual))

if not mismatches:
    print("No case-only mismatches found.")
    sys.exit(0)

print("Found case-only mismatches:")
for old, actual in mismatches:
    print(f"  tracked: {old}  ->  actual on disk: {actual}")

# set git to be case-sensitive for this repo
run(["git","config","core.ignorecase","false"])

# Step 1: move tracked names to temporary names
temps = []
for old, actual in mismatches:
    temp = old + ".casefix." + uuid.uuid4().hex
    temp_dir = os.path.dirname(temp)
    if temp_dir and not os.path.exists(temp_dir):
        os.makedirs(temp_dir, exist_ok=True)
    run(["git","mv","-f","--", old, temp])
    temps.append((temp, actual))

# Commit step 1
run(["git","commit","-m","Rename files to temporary names to fix casing"])

# Step 2: move temps to desired actual names (with correct case)
for temp, actual in temps:
    # ensure target directory exists in git index
    os.makedirs(os.path.dirname(actual) or '.', exist_ok=True)
    run(["git","mv","-f","--", temp, actual])

run(["git","commit","-m","Apply correct filename casing"])

# Push changes
run(["git","push"]) 

print("Done: pushed case-only renames.")
