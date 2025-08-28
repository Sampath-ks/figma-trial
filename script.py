import os

# base directory
base_dir = r"E:\backup\figma_project"

# folders you need
folders = [
    "assets",
    "assets/images",
    "assets/fonts",
    "css",
    "js",
]

# base files you need
files = [
    "index.html",
    "css/style.css",
    "js/script.js"
]

# create folders
for folder in folders:
    os.makedirs(os.path.join(base_dir, folder), exist_ok=True)

# create base files if not already there
for file in files:
    file_path = os.path.join(base_dir, file)
    if not os.path.exists(file_path):
        with open(file_path, "w") as f:
            if file.endswith("html"):
                f.write("<!DOCTYPE html>\n<html>\n<head>\n<title>Figma Project</title>\n<link rel='stylesheet' href='css/style.css'>\n</head>\n<body>\n<script src='js/script.js'></script>\n</body>\n</html>")
            elif file.endswith("css"):
                f.write("/* style.css */\nbody { margin: 0; font-family: Arial, sans-serif; }")
            elif file.endswith("js"):
                f.write("// script.js\nconsole.log('JS working');")

print("✅ Project structure created successfully!")
