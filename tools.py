import os
from langchain_core.tools import tool

@tool
def get_file_tree(directory_path: str) -> str:
    """
    Returns the directory structure of given path.
    Use this to explore the repository and find interesting files to analysis.
    """
    tree = []
    # ignore the standard environments and hidden folders to save the agent's memory
    ignore_dirs = {'.git', 'venv', '__pycache', 'node_modules', '.env'}

    try:
        for root, dirs, files in os.walk(directory_path):
            # modify dirs in-place to skip ignored directories
            dirs[:] = [d for d in dirs if d not in ignore_dirs]

            for file in files:
                tree.append(os.path.join(root, file))

        if not tree:
            return "Direcotry is empty or doesn't exist"

        return "\n".join(tree)
    except Exception as e:
        return f"Error reading directory: {e}"

@tool
def read_file(file_path: str) -> str:
    """
    Reads and returns the content of a specific file.
    Use this to analyze the code for vulnerabilities after finding a file in the tree
    """
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return f.read()
    except Exception as e:
        return f"Error reading file {file_path}: {e}"

# we group these tools together, so we can easily pass them to out LangGraph agent later
repo_tools = [get_file_tree, read_file]