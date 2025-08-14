# write_file
# creates a file if it doesnt exists
# or overwrites an existing file
# with the new content

import os

from google.genai import types


def write_file_content(working_directory: str, file_path: str, content: str) -> str:
    abs_working_directory = os.path.abspath(working_directory)
    relative_path = os.path.join(os.path.join(working_directory, file_path))
    abs_file_path = os.path.abspath(relative_path)

    if not abs_file_path.startswith(abs_working_directory):
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

    if not os.path.exists(abs_file_path):
        try:
            os.makedirs(os.path.dirname(abs_file_path), exist_ok=True)
        except Exception as e:
            return f"Error: File path error; {e}, {abs_file_path}"

    try:
        with open(abs_file_path, "w") as file:
            file.write(content)
            return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f"Error: Can't open file; {e}"


# test = write_file("calculator/", "abc.txt", "this is a test")
# print(test)


schema_write_file_content = types.FunctionDeclaration(
    name="write_file_content",
    description="Executes Python scripts from a specified working directory and returns their complete output, including both standard output and error streams, along with any command-line arguments you want to pass to the script. It provides a programmatic way to run Python files and capture their results as formatted strings, making it perfect for automating script execution and collecting their output.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The target file path where content should be written, relative to the working directory.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The text content that will overwrite the existing file or be written to a new file.",
            ),
        },
    ),
)
