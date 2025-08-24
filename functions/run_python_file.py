import os
import subprocess


def run_python_file(working_directory, file_path, args=[]):
    try:
        # Check if the full path is within the working directory  
        working_dir = os.path.abspath(working_directory)  
        full_path = os.path.abspath(os.path.join(working_directory, file_path))
        

        if not full_path.startswith(working_dir):
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        # Check if the file_path exist
        if not os.path.exists(full_path):
            return f'Error: File "{file_path}" not found.'

        #check if ends with .pu
        if not file_path.endswith('.py'):
            return f'Error: "{file_path}" is not a Python file.'
        
    
        completed_process = subprocess.run(["python", full_path] + args, capture_output=True, text=True, cwd=working_directory, timeout=30)
    
    
        output = ""

        if completed_process.stdout:
            output += f"STDOUT: {completed_process.stdout.strip()}"

        if completed_process.stderr:
            output += f"STDERR: {completed_process.stderr.strip()}"

        if completed_process.returncode != 0:
            output += f"Process exited with code {completed_process.returncode}"

        if not output.strip():
            output = "No output produced."
        
        return output
    
    except Exception as e:
        return f"Error: executing Python file: {e}"