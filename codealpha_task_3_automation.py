# CodeAlpha Task 3 - Task Automation

import os

source_folder = "My_Files"
destination_folder = "JPG_Images"

# Create folders
os.makedirs(source_folder, exist_ok=True)
os.makedirs(destination_folder, exist_ok=True)

# Create sample files
sample_files = ["photo1.jpg", "photo2.jpg", "document.txt"]

for file in sample_files:
    with open(os.path.join(source_folder, file), "w") as f:
        f.write("Sample file")

count = 0

# Move JPG files
for file in os.listdir(source_folder):
    if file.lower().endswith(".jpg"):
        source = os.path.join(source_folder, file)
        destination = os.path.join(destination_folder, file)

        os.rename(source, destination)
        count += 1

print("===== JPG FILE ORGANIZER =====")
print("Automation completed successfully!")
print("Total JPG files moved:", count)
print("Files moved to:", destination_folder)