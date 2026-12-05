'''
Shutil Module in Python
The shutil module in Python stands for Shell Utilities. It provides functions to perform high-level file and directory operations,
such as copying, moving, deleting, and managing files and folders.
It is a built-in Python module, so you don't need to install it.


Important functions of shutil

| Function                  | Description                          |
| ------------------------- | ------------------------------------ |
| `shutil.copy()`           | Copies a file                        |
| `shutil.copy2()`          | Copies a file along with metadata    |
| `shutil.copyfile()`       | Copies only file contents            |
| `shutil.copytree()`       | Copies an entire directory           |
| `shutil.move()`           | Moves a file or directory            |
| `shutil.rmtree()`         | Deletes a directory and its contents |
| `shutil.disk_usage()`     | Shows disk usage                     |
| `shutil.make_archive()`   | Creates ZIP or other archive files   |
| `shutil.unpack_archive()` | Extracts archive files               |
| `shutil.which()`          | Finds the location of an executable  |

'''
import shutil


# copy() - Copies a file from one location to another.
shutil.copy("source.txt", "destination.txt")

# copy2() - Copies a file along with its metadata, such as modification time.
shutil.copy2("source.txt", "backup.txt")

# copytree() - Copies an entire folder, including its files and subfolders.
shutil.copytree("demo", "backup_folder")

# move() - Moves a file from one location to another.
shutil.move("new_folder", "backup_folder/new_folder")

# rmtree() - Deletes an entire directory, including all its contents.
# This permanently removes the directory and its contents. Use carefully.
shutil.rmtree("backup_folder")

# disk_usage() - Displays total, used, and free disk space.
result = shutil.disk_usage("C:/")
print("Total:", result.total)
print("Used:", result.used)
print("Free:", result.free)

# make_archive() - Creates a ZIP archive of a directory.
shutil.make_archive(
    "backup",
    "zip",
    "demo"
)

# unpack_archive() - Extracts an archive.
shutil.unpack_archive(
    "backup.zip",
    "extracted_folder"
)
print("Extraction completed!")


# which() - Finds the location of an executable program.
result = shutil.which("python")
print(result)


'''
Important points to remember
- shutil is a built-in Python module.
- It is mainly used for file and directory management.
- It works with files, folders, and archives.
- It is commonly used in automation, backup scripts, and system administration.

'''
