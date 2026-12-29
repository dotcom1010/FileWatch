from pathlib import Path
import hashlib

# Only scan your own test folder or folders you have permission to access.
TEST_FOLDER = Path(r"D:\PROJECTWEEK1\test_folder")

def hash_file(file_path):
    """Calculate and return the SHA-256 hash of a file."""
    sha256 = hashlib.sha256()

    try:
        with file_path.open("rb") as file:
            while True:
                chunk = file.read(4096)

                if not chunk:
                    break

                sha256.update(chunk)

        return sha256.hexdigest()

    except (OSError, PermissionError) as error:
        print(f"[ERROR] Cannot read '{file_path.name}': {error}")
        return None

def main():
    print("=" * 60)
    print("FileWatch - SHA-256 File Integrity Checker")
    print("=" * 60)

    if not TEST_FOLDER.exists():
        print(f"[ERROR] Folder not found: {TEST_FOLDER}")
        print("Please check the folder path.")
        return

    if not TEST_FOLDER.is_dir():
        print(f"[ERROR] The specified path is not a folder: {TEST_FOLDER}")
        return

    try:
        files = sorted(
            item for item in TEST_FOLDER.iterdir()
            if item.is_file()
        )
    except OSError as error:
        print(f"[ERROR] Cannot access the folder: {error}")
        return

    if not files:
        print("[INFO] No files found in the test folder.")
        return

    successful = 0
    failed = 0

    for file_path in files:
        file_hash = hash_file(file_path)

        if file_hash is not None:
            print(f"\nFile: {file_path.name}")
            print(f"SHA-256: {file_hash}")
            successful += 1
        else:
            failed += 1

    print("\n" + "=" * 60)
    print(f"Files processed successfully: {successful}")
    print(f"Files that could not be read: {failed}")
    print("Scan completed.")
    print("=" * 60)

if __name__ == "__main__":
    main()