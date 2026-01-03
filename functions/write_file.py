import os

def write_file(working_directory, file_path, content):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_file_path = os.path.normpath(os.path.join(working_dir_abs, file_path))   
        target_dir = os.path.dirname(target_file_path)
        
        # Will be True or False
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs 
        if not valid_target_dir:
            return f'Error: Cannot list "{file_path}" as it is outside the permitted working directory'
        
        if os.path.isdir(target_file_path):
            return f'Error: Cannot write to "{target_file_path}" as it is a directory'
        # Ensure the parent directory exists

        if target_dir:
            os.makedirs(target_dir, exist_ok=True)

        with open(target_file_path, "w") as f:
            f.write(content)
        
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

    except Exception as e:
        return f"Error: {e}"


from google.genai import types
schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Lists the contents of files in a specified directory relative to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path of the requested file",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Contents to be written in the file path specified",
            ),
        },
        required=['file_path', 'content']
    ),
)