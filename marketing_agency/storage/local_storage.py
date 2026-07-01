import pathlib
from .base_storage import BaseStorage

class LocalStorage(BaseStorage):
    """
    Local filesystem storage implementation.
    Supports both raw bytes and Vertex AI Image objects.
    """

    def __init__(self, base_dir: str = "generated_assets"):
        self.base_dir = pathlib.Path(base_dir)
        self.base_dir.mkdir(parents=True, exist_ok=True)

    def _get_path(self, file_id: str, extension: str = "png") -> pathlib.Path:
        if not file_id.endswith(f".{extension}"):
            file_id = f"{file_id}.{extension}"
        return self.base_dir / file_id

    def save(self, file_id: str, data: any, extension: str = "png") -> str:
        file_path = self._get_path(file_id, extension)
        
        if hasattr(data, "save"):
            # It's a Vertex AI Image object
            data.save(location=str(file_path.absolute()))
        elif isinstance(data, bytes):
            # It's raw byte data
            file_path.write_bytes(data)
        else:
            raise ValueError(f"Unsupported data type for LocalStorage: {type(data)}")
            
        return str(file_path.absolute())

    def load(self, file_id: str) -> bytes:
        file_path = self._get_path(file_id)
        if not file_path.exists():
            raise FileNotFoundError(f"File not found: {file_path}")
        return file_path.read_bytes()

    def delete(self, file_id: str) -> bool:
        file_path = self._get_path(file_id)
        if file_path.exists():
            file_path.unlink()
            return True
        return False

    def exists(self, file_id: str, extension: str = "png") -> bool:
        return self._get_path(file_id, extension).exists()
