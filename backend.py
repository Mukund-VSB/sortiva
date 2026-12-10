from pathlib import Path
import shutil


# File categories and supported extensions
CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg"],
    "Documents": [".pdf", ".docx", ".doc", ".txt", ".xlsx", ".pptx", ".csv"],
    "Videos": [".mp4", ".mkv", ".avi", ".mov"],
    "Audio": [".mp3", ".wav", ".aac", ".flac"],
    "Archives": [".zip", ".rar", ".7z", ".tar", ".gz"],
    "Code Files": [".py", ".java", ".c", ".cpp", ".html", ".css", ".js"],
    "Others": []
}


# Identify the category of a file
def get_category(filename):
    extension = Path(filename).suffix.lower()

    for category, extensions in CATEGORIES.items():
        if extension in extensions:
            return category

    return "Others"


# Prevent overwriting duplicate filenames
def get_unique_path(destination):
    counter = 1
    original = destination

    while destination.exists() or destination.is_symlink():
        destination = original.with_name(
            f"{original.stem}_{counter}{original.suffix}"
        )
        counter += 1

    return destination


# Preview files without moving them
def preview_files(folder_path):
    folder = Path(folder_path)

    if not folder.is_dir():
        raise ValueError("Invalid folder selected.")

    summary = {category: 0 for category in CATEGORIES}
    files = []

    for file in folder.iterdir():
        if file.is_file() and not file.is_symlink():
            category = get_category(file.name)
            summary[category] += 1

            files.append({
                "name": file.name,
                "category": category
            })

    return files, summary


# Organize files into category folders
def organize_files(folder_path):
    folder = Path(folder_path)
    files, _ = preview_files(folder_path)

    summary = {category: 0 for category in CATEGORIES}
    errors = []

    for file in files:
        source = folder / file["name"]
        category = file["category"]
        category_folder = folder / category

        try:
            if category_folder.is_symlink():
                raise ValueError("Linked folders are not supported.")

            category_folder.mkdir(exist_ok=True)

            destination = get_unique_path(
                category_folder / source.name
            )

            shutil.move(str(source), str(destination))
            summary[category] += 1

        except Exception as error:
            errors.append(f"{source.name}: {error}")

    return sum(summary.values()), summary, errors