import os
import shutil
from pathlib import Path
FILE_CATEGORIES = {
    # Documents
    ".pdf": "Documents",
    ".doc": "Documents",
    ".docx": "Documents",
    ".txt": "Documents",
    ".xlsx": "Documents",
    ".pptx": "Documents",

    # Images
    ".jpg": "Images",
    ".jpeg": "Images",
    ".png": "Images",
    ".gif": "Images",
    ".webp": "Images",

    # Audio
    ".mp3": "Audio",
    ".wav": "Audio",
    ".aac": "Audio",

    # Videos
    ".mp4": "Videos",
    ".mkv": "Videos",
    ".mov": "Videos",

    # Archives
    ".zip": "Archives",
    ".rar": "Archives",
    ".7z": "Archives"
}
def create_category_folders(destination):
    """Create a folder for each file category."""

    categories = set(FILE_CATEGORIES.values()) | {"Others"}

    for category in categories:
        folder_path = destination / category
        folder_path.mkdir(parents=True, exist_ok=True)
def get_category(file_path):
    """Return the category for a file based on its extension."""

    extension = file_path.suffix.lower()

    return FILE_CATEGORIES.get(extension, "Others") 
def get_unique_path(destination_path):
    """Generate a unique filename if the destination already exists."""

    if not destination_path.exists():
        return destination_path

    parent = destination_path.parent
    stem = destination_path.stem
    suffix = destination_path.suffix

    counter = 1

    while True:
        new_name = f"{stem}_{counter}{suffix}"
        new_path = parent / new_name

        if not new_path.exists():
            return new_path

        counter += 1
def organize_files(source, destination):
    """Organize files into folders based on their extensions."""

    source = Path(source)
    destination = Path(destination)

    # Check whether the source folder exists.
    if not source.exists():
        print("Error: The source folder does not exist.")
        return

    if not source.is_dir():
        print("Error: The source path is not a folder.")
        return

    if source.resolve() == destination.resolve():
        print("Error: Source and destination folders must be different.")
        return

    # Create destination folders.
    create_category_folders(destination)

    moved_count = 0
    skipped_count = 0

    # Scan the source folder.
    with os.scandir(source) as entries:
        for entry in entries:

            if not entry.is_file():
                continue

            file_path = Path(entry.path)

            # Identify the appropriate category.
            category = get_category(file_path)

            # Build the destination path.
            category_folder = destination / category
            destination_path = get_unique_path(
                category_folder / file_path.name
            )

            try:
                shutil.move(str(file_path), str(destination_path))
                print(f"Moved: {file_path.name} -> {category}/")
                moved_count += 1

            except FileExistsError:
                print(f"Skipped: {file_path.name} already exists.")
                skipped_count += 1

            except PermissionError:
                print(f"Permission denied: {file_path.name}")
                skipped_count += 1

            except OSError as error:
                print(f"Could not move {file_path.name}: {error}")
                skipped_count += 1

    # Display the results.
    print("\n========== ORGANIZATION SUMMARY ==========")
    print(f"Files successfully moved: {moved_count}")
    print(f"Files skipped: {skipped_count}")
    print("==========================================")
def main():
    """Start the file organization process."""

    project_folder = Path(__file__).resolve().parent

    source_folder = project_folder / "sample_files"
    destination_folder = project_folder / "Organized_Files"

    print("Starting File Organizer...")
    print(f"Source folder: {source_folder}")
    print(f"Destination folder: {destination_folder}")

    organize_files(source_folder, destination_folder)


if __name__ == "__main__":
    main()                   