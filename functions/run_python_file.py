import os
import subprocess

def run_python_file(working_directory, file_path, args=None):

    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_file_path = os.path.normpath(os.path.join(working_dir_abs, file_path))   
        target_dir = os.path.dirname(target_file_path)
        
        # Will be True or False
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs 

        if not valid_target_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        
        if os.path.isdir(target_file_path):
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        
        if not file_path or not os.path.isfile(target_file_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'

        if not target_file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", target_file_path]
        if args:
            command.extend(args)
        completedprocess = subprocess.run(command, capture_output = True, timeout = 30, cwd = working_dir_abs,text=True)

        output_string = ""
        if completedprocess.returncode != 0 :
            output_string += f"Process exited with code {completedprocess.returncode}"
        
        if not completedprocess.stdout.strip() and not completedprocess.stderr.strip():
            output_string += "No output produced"

        output_string += f"STDOUT: {completedprocess.stdout} STDERR:{completedprocess.stderr}"
        return output_string


    except Exception as e:
        return f"Error: executing Python file: {e}"

from google.genai import types
schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Run a command on the file with optional arguments",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path of the requested file",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="Any additiona optional arguments provided to do run the command",
                items = types.Schema(
                    type = types.Type.STRING,
                    description="An individual argument string."
                )
            ),
        },
        required=['file_path']
    ),
)