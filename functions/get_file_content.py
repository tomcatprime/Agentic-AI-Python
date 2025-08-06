import os
from functions.config import MAX_CHAR

MAX_CHAR = 10000
def get_file_content(working_directory, file_path):
    try:
        # Create the full path by joining working_directory and directory
        full_path = os.path.abspath(os.path.join(working_directory, file_path))
        working_directory = os.path.abspath(working_directory)
        
        # Check if the full path is within the working directory
        if not full_path.startswith(working_directory):
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        
        # If the file_path is not a file, again, return an error string
        if not os.path.isfile(full_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        
        with open(full_path, "r", encoding="utf-8") as file:
            file_content_string = file.read(MAX_CHAR)
            
            if len(file_content_string) > MAX_CHAR:
                file_content_string = file_content_string[:MAX_CHAR]
                file_content_string += f'[...File "{file_path}" truncated at {MAX_CHAR} characters"]'
            return file_content_string
    
    except (OSError, PermissionError) as e:
        return f"Error: {str(e)}"