# run_python_code is a function
# that lets the LLM to run arbitray code
# in the working directory
# LOL
import os
from subprocess import run

from google.genai import types


def run_python_file(
    working_directory: str, file_path: str, args: list[str] = []
) -> list:
    abs_working_dir = os.path.abspath(working_directory)
    relative_dir = os.path.join(working_directory, file_path)
    abs_file_path = os.path.abspath(relative_dir)

    if not abs_file_path.startswith(abs_working_dir):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

    if not os.path.exists(abs_file_path):
        return f'Error: File "{file_path}" not found.'

    if not abs_file_path.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file.'
    try:
        new_subprocess = run(
            [
                "python3",
                f"{abs_file_path}",
            ]
            + args,
            timeout=30,
            capture_output=True,
            text=True,
        )

        output = []

        if new_subprocess.stdout:
            output.append(f"STDOUT:\n{new_subprocess.stdout}")
        if new_subprocess.stderr:
            output.append(f"STDERR:\n{new_subprocess.stderr}")

        if new_subprocess.returncode != 0:
            return output.append(f"Pocess exited with code {new_subprocess.returncode}")
        return "\n".join(output) if output else "No output produced."
    except Exception as e:
        return f"Error: executing Python file: {e}"


schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes Python scripts from a specified working directory and returns their complete output, including both standard output and error streams, along with any command-line arguments you want to pass to the script. It provides a programmatic way to run Python files and capture their results as formatted strings, making it perfect for automating script execution and collecting their output.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the Python file to execute, relative to the working directory.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING,
                    description="Optional arguments to pass to the Python file.",
                ),
                description="Optional list of command-line arguments to pass to the Python script during execution.",
            ),
        },
        required=["file_path"],
    ),
)
