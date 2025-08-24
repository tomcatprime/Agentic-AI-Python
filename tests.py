from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content
from functions.write_file import write_file
from functions.run_python_file import run_python_file

def test():
    print(run_python_file("calculator", "main.py"))                      # Should show calculator usage
    print(run_python_file("calculator", "main.py", ["3 + 5"]))          # Should evaluate expression
    print(run_python_file("calculator", "tests.py"))                    # Should run calculator tests
    print(run_python_file("calculator", "../main.py"))                  # Should error (outside)
    print(run_python_file("calculator", "nonexistent.py"))  


if __name__ == "__main__":
    test()