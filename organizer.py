import json
from pathlib import Path
import shutil

CONFIG_PATH = Path(__file__).parent / "config.json"

def load_config():
    with open(CONFIG_PATH, "r") as config_file:
        return json.load(config_file)

def save_config(config_data):
    """
    Save updated configuration settings to config.json.
    """
    with open(CONFIG_PATH, "w") as config_file:
        json.dump(config_data, config_file, indent=4)

CONFIG = load_config()
CATEGORIES = CONFIG["categories"]

def normalize_extension(extension):
    """
    Format a file extension to lowercase with a leading dot.

    Args:
        extension: Raw extension string entered by the user.

    Returns:
        Normalized extension string (e.g. .py).

    Raises:
        ValueError: If the extension is empty.
    """
    extension = extension.strip().lower()

    if not extension:
        raise ValueError("Extension cannot be empty.")

    if not extension.startswith("."):
        extension = f".{extension}"

    return extension

def add_extension_to_category(category, extension):
    """
    Add a file extension to a category and update config.json.

    Args:
        category: Name of the target category.
        extension: File extension to add.

    Returns:
        The normalized extension that was added.

    Raises:
        ValueError: If the category or extension is empty.
    """
    category = category.strip()

    if not category:
        raise ValueError("Category name cannot be empty.")

    extension = normalize_extension(extension)

    # Remove from other categories so an extension only maps to one folder.
    for existing_category, extensions in CATEGORIES.items():
        if extension in extensions and existing_category != category:
            extensions.remove(extension)

    if category not in CATEGORIES:
        CATEGORIES[category] = []

    if extension not in CATEGORIES[category]:
        CATEGORIES[category].append(extension)

    save_config(CONFIG)
    return extension

def remove_extension_from_category(category, extension):
    """
    Remove a file extension from a category and update config.json.

    Args:
        category: Name of the category.
        extension: File extension to remove.

    Returns:
        The normalized extension that was removed.

    Raises:
        ValueError: If the category or extension is not found.
    """
    category = category.strip()

    if category not in CATEGORIES:
        raise ValueError("Category does not exist.")

    extension = normalize_extension(extension)

    if extension not in CATEGORIES[category]:
        raise ValueError("Extension not found in this category.")

    CATEGORIES[category].remove(extension)
    save_config(CONFIG)
    return extension

def display_categories():
    """
    Display all current file categories and settings.
    """
    print("\n========== CURRENT SETTINGS ==========")

    for category, extensions in CATEGORIES.items():
        ext_list = ", ".join(extensions) if extensions else "(none)"
        print(f"{category}: {ext_list}")

    print(f"Other category: {CONFIG['other_category']}")
    print(f"Ask confirmation: {CONFIG['ask_confirmation']}")
    print("======================================")

def customize_categories_menu():
    """
    Display a menu allowing the user to customize categories and settings.
    """
    while True:
        display_categories()

        print("\n[1] Add category or extension")
        print("[2] Remove extension")
        print("[3] Toggle confirmation prompt")
        print("[4] Back")

        choice = input("\nChoose an option (1-4): ").strip()

        if choice == "1":
            category = input("Enter category name: ").strip()
            extension = input("Enter file extension (e.g. .py): ").strip()

            try:
                added = add_extension_to_category(category, extension)
                print(f"\nAdded {added} to {category}.")
            except ValueError as error:
                print(f"\nError: {error}")

        elif choice == "2":
            category = input("Enter category name: ").strip()
            extension = input("Enter file extension to remove: ").strip()

            try:
                removed = remove_extension_from_category(category, extension)
                print(f"\nRemoved {removed} from {category}.")
            except ValueError as error:
                print(f"\nError: {error}")

        elif choice == "3":
            CONFIG["ask_confirmation"] = not CONFIG["ask_confirmation"]
            save_config(CONFIG)
            print(f"\nAsk confirmation set to {CONFIG['ask_confirmation']}.")

        elif choice == "4":
            break

        else:
            print("\nInvalid input. Please enter 1, 2, 3, or 4.")

def scan_directory(directory):
    """
    Scan a directory and return all files inside it.

    Args:
        directory: Path to the directory to scan.

    Returns:
        A list of file paths.

    Raises:
        ValueError: If the directory does not exist or is invalid.
    """
    if not str(directory).strip():
        raise ValueError("Directory path cannot be empty.")

    path = Path(directory)

    if not path.exists():
        raise ValueError("Directory does not exist.")

    if not path.is_dir():
        raise ValueError("The provided path is not a directory.")

    files = []

    for item in path.iterdir():
        # Skip subdirectories so existing category folders are not moved.
        if item.is_file():
            files.append(item)

    return files

def categorize_file(file):
    """
    Determine the category of a file based on its extension.

    Args:
        file: Path object representing a file.

    Returns:
        The file's category, or Other if unknown.
    """
    extension = file.suffix.lower()

    for category, extensions in CATEGORIES.items():
        if extension in extensions:
            return category

    return CONFIG["other_category"]

def organize_files(files, directory):
    """
    Organize files and track the number moved into each category.

    Returns:
        A dictionary containing the number of files per category.
    """
    category_counts = {}

    for file in files:
        category = categorize_file(file)
        move_file(file, category, directory)

        category_counts[category] = (
            category_counts.get(category, 0) + 1
        )

    return category_counts

def display_report(category_counts):
    """
    Display a summary of the organization process.
    """
    total_files = sum(category_counts.values())

    print("\n========== ORGANIZATION COMPLETE ==========")
    print(f"\nFiles organized: {total_files}\n")

    categories = list(CATEGORIES)
    if CONFIG["other_category"] not in categories:
        categories.append(CONFIG["other_category"])

    for category in categories:
        count = category_counts.get(category, 0)

        if count > 0:
            print(f"{category}: {count}")

    print("\nOperation completed successfully!")
    print("============================================")

def preview_organization(files, directory):
    """
    Display the planned organization without moving files.

    Args:
        files: List of files to organize.
        directory: The directory being organized.
    """
    print("\n========== ORGANIZATION PREVIEW ==========")

    if not files:
        print("No files to organize.")
        return

    for file in files:
        category = categorize_file(file)
        destination = directory / category

        target = get_unique_destination(destination, file.name)

        relative_target = target.relative_to(directory)

        print(f"{file.name} -> {relative_target}")

    print("\n==========================================")
    print(f"Total files to organize: {len(files)}")

def confirm_action():
    """
    Ask the user whether to proceed with organization.

    Returns:
        True if the user confirms, False otherwise.
    """
    while True:
        answer = input("\nProceed with organization? (y/n): ").strip().lower()

        if answer == "y":
            return True

        if answer == "n":
            return False

        print("Invalid input. Please enter 'y' or 'n'.")

def get_unique_destination(destination, filename):
    """
    Generate a unique destination path to prevent overwriting files.

    If the filename already exists, append a number before
    the extension (e.g. homework_1.pdf).
    """
    destination = Path(destination)
    original_file = Path(filename)

    target = destination / filename
    counter = 1

    while target.exists():
        new_name = (
            f"{original_file.stem}_{counter}"
            f"{original_file.suffix}"
        )
        target = destination / new_name
        counter += 1

    return target

def move_file(file, category, directory):
    """
    Move a file into its category folder without overwriting.
    """
    destination = directory / category
    destination.mkdir(exist_ok=True)

    target = get_unique_destination(destination, file.name)
    shutil.move(str(file), str(target))

def organize_directory():
    """
    Prompt the user for a directory and run the organization workflow.
    """
    directory = input("\nEnter directory path: ").strip()

    try:
        files = scan_directory(directory)
        path = Path(directory)

        print(f"\nFound {len(files)} files.")

        preview_organization(files, path)

        if not files:
            return

        if not CONFIG["ask_confirmation"] or confirm_action():
            category_counts = organize_files(files, path)
            display_report(category_counts)
        else:
            print("\nOrganization cancelled.")

    except ValueError as error:
        print(f"\nError: {error}")

def main():
    while True:
        print("\n===== SMART FILE ORGANIZER =====")
        print("[1] Organize a directory")
        print("[2] Customize categories")
        print("[3] Exit")

        choice = input("\nChoose an option (1-3): ").strip()

        if choice == "1":
            organize_directory()
        elif choice == "2":
            customize_categories_menu()
        elif choice == "3":
            print("\nGoodbye!")
            break
        else:
            print("\nInvalid input. Please enter 1, 2, or 3.")

if __name__ == "__main__":
    main()
