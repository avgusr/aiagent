import os

from google.genai import types

# get_files_info() function
# accepts a directory path and returns a string
# represents the contents of the directory


def get_files_info(working_directory, directory="."):
    # working directory   is an absolute path
    # directory is a relative path /dir
    abs_working_directory = os.path.abspath(working_directory)
    target_dir = os.path.abspath(os.path.join(abs_working_directory, directory))
    if not target_dir.startswith(abs_working_directory):
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    if not os.path.isdir(target_dir):
        return f'Error: "{directory}" is not a directory'

    dir_content = ""
    target_dir_list = os.listdir(target_dir)
    for _ in target_dir_list:
        full_path = os.path.join(target_dir, _)
        try:
            dir_content += f"- {_}: file_size={os.path.getsize(full_path)}, is_dir={os.path.isdir(full_path)}\n"
        except Exception as e:
            return f'Error: "{e}".'
    return dir_content


schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)
