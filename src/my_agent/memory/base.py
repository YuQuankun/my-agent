"""
Base memory implementation using template pattern.

This module provides the base class for memory implementations in the agent system.
"""

from abc import ABC, abstractmethod
from typing import Dict, Any, Optional, List
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class Memory(ABC):
    """Abstract base class for memory implementations using template pattern."""

    def __init__(self, name: str, config: Optional[Dict[str, Any]] = None):
        """
        Initialize the memory system.

        Args:
            name: Name of the memory system
            config: Configuration dictionary
        """
        self.name = name
        self.config = config or {}
        self._setup()

    def _setup(self) -> None:
        """Setup method called during initialization."""
        logger.info(f"Setting up memory: {self.name}")
        self._initialize_memory()

    @abstractmethod
    def _initialize_memory(self) -> None:
        """Initialize memory components - must be implemented by subclasses."""
        pass

    @abstractmethod
    def store(self, key: str, value: Any) -> bool:
        """
        Store a value in memory.

        Args:
            key: Key to store the value under
            value: Value to store

        Returns:
            True if storage was successful, False otherwise
        """
        pass

    @abstractmethod
    def retrieve(self, key: str) -> Optional[Any]:
        """
        Retrieve a value from memory.

        Args:
            key: Key to retrieve

        Returns:
            The stored value or None if not found
        """
        pass

    @abstractmethod
    def delete(self, key: str) -> bool:
        """
        Delete a value from memory.

        Args:
            key: Key to delete

        Returns:
            True if deletion was successful, False otherwise
        """
        pass

    @abstractmethod
    def clear(self) -> bool:
        """
        Clear all memory contents.

        Returns:
            True if clearing was successful, False otherwise
        """
        pass

    def __str__(self) -> str:
        return f"Memory(name='{self.name}')"

    def __repr__(self) -> str:
        return f"Memory(name='{self.name}', config={self.config})"