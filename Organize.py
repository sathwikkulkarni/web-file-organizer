import os
import shutil

FILE_CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg"],
    "Documents": [".pdf", ".docx", ".doc", ".txt", ".xlsx", ".pptx", ".csv"],
    "Videos": [".mp4", ".mov", ".avi", ".mkv"],
    "Audio": [".mp3", ".wav", ".aac", ".flac"],
    "Archives": [".zip", ".rar", ".tar", ".gz", ".7z"],
}

def get_category(extension):
    for category, extensions in FILE_CATEGORIES.items():
        if extension in extensions:
            return category
    return "Others"

def get_unique_path(destination_folder, filename):
    base_name, ext = os.path.splitext(filename)
    candidate = os.path.join(destination_folder, filename)
    counter = 1

    while os.path.exists(candidate):
        new_name = f"{base_name}_{counter}{ext}"
        candidate = os.path.join(destination_folder, new_name)
        counter += 1

    return candidate

def organize_folder(folder_path):
    folder_path = os.path.expanduser(folder_path.strip())

    if not os.path.isdir(folder_path):
        print(f"Error: '{folder_path}' is not a valid folder.")
        return

    moved_count = 0

    for filename in os.listdir(folder_path):
        # Skip hidden macOS files like .DS_Store
        if filename.startswith("."):
            continue

        source_path = os.path.join(folder_path, filename)

        if os.path.isdir(source_path):
            continue

        _, ext = os.path.splitext(filename)
        category = get_category(ext.lower())

        category_folder = os.path.join(folder_path, category)
        os.makedirs(category_folder, exist_ok=True)

        destination_path = get_unique_path(category_folder, filename)
        shutil.move(source_path, destination_path)
        print(f"Moved: {filename} -> {category}/{os.path.basename(destination_path)}")
        moved_count += 1

    print(f"\nDone! Organized {moved_count} files.")

if __name__ == "__main__":
    target = input("Enter folder path to organize (or press Enter for 'messy_folder'): ").strip()
    if not target:
        target = "messy_folder"
    organize_folder(target)
    