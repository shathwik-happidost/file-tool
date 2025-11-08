import os
import glob
import shutil
from typing import Type
from pydantic import BaseModel, Field
from langchain.tools import BaseTool


class FileToolInput(BaseModel):
    operation: str = Field(..., description="Operation to perform: read, write, delete, find, list, mkdir, rmdir, rename")
    target: str | None = Field(None, description="Target file or directory path")
    content: str | None = Field(None, description="File content to write (for write operation)")
    new_name: str | None = Field(None, description="New name for rename operation")
    pattern: str | None = Field(None, description="Pattern for find operation")
    directory: str | None = Field(".", description="Directory to operate in")


class FileManagerTool(BaseTool):
    name: str = "file_manager"
    description: str = (
        "Manages files and directories. Supports operations: "
        "read, write, delete, find, list, mkdir, rmdir, rename."
    )
    args_schema: Type[BaseModel] = FileToolInput

    def _resolve_path(self, path: str) -> str:
        """Expand ~ and make absolute path."""
        if not path:
            return path
        return os.path.abspath(os.path.expanduser(path))

    def _run(
        self,
        operation: str,
        target: str = None,
        content: str = None,
        new_name: str = None,
        pattern: str = None,
        directory: str = ".",
    ):
        try:
            directory = self._resolve_path(directory)
            target = self._resolve_path(target) if target else None
            new_name = self._resolve_path(new_name) if new_name else None

            if operation == "read":
                with open(target, "r") as f:
                    return f.read()

            elif operation == "write":
                os.makedirs(os.path.dirname(target), exist_ok=True)
                with open(target, "w") as f:
                    f.write(content or "")
                return f"File '{target}' written successfully."

            elif operation == "delete":
                os.remove(target)
                return f"File '{target}' deleted."

            elif operation == "find":
                matches = glob.glob(os.path.join(directory, pattern or "*"))
                return f"Matching files: {matches}"

            elif operation == "list":
                entries = os.listdir(directory)
                return f"Contents of {directory}: {entries}"

            elif operation == "mkdir":
                os.makedirs(target, exist_ok=True)
                return f"Directory '{target}' created."

            elif operation == "rmdir":
                shutil.rmtree(target)
                return f"Directory '{target}' removed."

            elif operation == "rename":
                os.rename(target, new_name)
                return f"Renamed '{target}' → '{new_name}'."

            else:
                return f"Invalid operation '{operation}'."

        except Exception as e:
            return f"Error: {str(e)}"

    async def _arun(self, **kwargs):
        raise NotImplementedError("Async version not implemented.")
