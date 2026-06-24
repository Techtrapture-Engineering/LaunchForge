from abc import ABC, abstractmethod

class BaseStorage(ABC):
    """
    Abstract interface for all storage adapters.
    Supports future implementation of Local Storage, GCS Storage, and S3 Storage.
    """

    @abstractmethod
    def save(self, file_id: str, data: bytes, extension: str = "png") -> str:
        """
        Saves byte data to storage and returns a resolvable URI or absolute path.
        """
        pass

    @abstractmethod
    def load(self, file_id: str) -> bytes:
        """
        Loads byte data from storage based on the file_id.
        """
        pass

    @abstractmethod
    def delete(self, file_id: str) -> bool:
        """
        Deletes the file from storage. Returns True if successful.
        """
        pass

    @abstractmethod
    def exists(self, file_id: str) -> bool:
        """
        Checks if the file exists in storage.
        """
        pass
