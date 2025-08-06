# write_file
# creates a file if it doesnt exists
# or overwrites an existing file
# with the new content

import os


def write_file(working_directory: str, file_path: str, content: str) -> str:
    abs_working_directory = os.path.abspath(working_directory)
    relative_path = os.path.join(os.path.join(working_directory, file_path))
    abs_file_path = os.path.abspath(relative_path)

    if not abs_file_path.startswith(abs_working_directory):
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

    if not os.path.exists(abs_working_directory):
        try:
            os.makedirs(abs_working_directory)
        except Exception as e:
            return f"Error: File path error; {e}"

    try:
        with open(abs_file_path, "w") as file:
            new_content = file.write(content)
            return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f"Error: Can't open file; {e}"


test = write_file("calculator/", "abc.txt", "this is a test")
print(test)
