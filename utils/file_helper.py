import os


def is_file_not_empty(file_path):
    """
       Checks if a file exists and contains data (size > 0 bytes). 
    """
    if os.path.exists(file_path):

        size = os.path.getsize(file_path)
        return size > 0
    else:
        print(f"Error: The File '{file_path}' was not found")
        return False
