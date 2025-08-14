# function get_file_content()
# grabs the content of a foile and returns it as a string
import os

from google.genai import types

from config.config import CHARACTER_LIMIT


def get_file_content(working_directory: str, file_path: str) -> str:
    abs_path: str = os.path.abspath(working_directory)
    relative_file_path: str = os.path.join(working_directory, file_path)
    abs_file_path: str = os.path.abspath(os.path.join(relative_file_path))

    if not abs_file_path.startswith(abs_path):
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

    if not os.path.isfile(abs_file_path):
        return f'Error: File not found or is not a regular file: "{file_path}"'

    try:
        with open(abs_file_path, "r") as file:
            full_text = file.read(CHARACTER_LIMIT)
    except Exception as e:
        return f"Error: {e}"
    if len(full_text) >= CHARACTER_LIMIT:
        return f'{full_text} [...File "{file_path}" truncated at 10000 characters]'
    return full_text
    # capped_text = ""
    # for word in full_text:
    #     for characer in word:
    #         if len(capped_text) < CHARACTER_LIMIT:
    #             capped_text += characer
    #         else:
    #             break


schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Securely reads and returns as a string the content of a specified file within a given working directory, handling errors and very large files by returning informative error or truncation messages as needed.Constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Indicates the path to the files  you want to read, relative to the working directory.",
            ),
        },
    ),
)
