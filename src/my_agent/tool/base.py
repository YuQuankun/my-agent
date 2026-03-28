"""
Base tool implementation using template pattern.

This module provides the base class for all tools used by the agent.
"""

from abc import ABC, abstractmethod
from typing import Dict, Any, Optional
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class Tool(ABC):
    """Abstract base class for tool implementations using template pattern."""

    def __init__(self, name: str, config: Optional[Dict[str, Any]] = None):
        """
        Initialize the tool.

        Args:
            name: Name of the tool
            config: Configuration dictionary
        """
        self.name = name
        self.config = config or {}
        self._setup()

    def _setup(self) -> None:
        """Setup method called during initialization."""
        logger.info(f"Setting up tool: {self.name}")
        self._initialize_tool()

    @abstractmethod
    def _initialize_tool(self) -> None:
        """Initialize tool components - must be implemented by subclasses."""
        pass

    @abstractmethod
    def execute(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Execute the tool using the template pattern.

        Args:
            input_data: Input data for the tool execution

        Returns:
            Dictionary containing execution results
        """
        pass

    def __str__(self) -> str:
        return f"Tool(name='{self.name}')"

    def __repr__(self) -> str:
        return f"Tool(name='{self.name}', config={self.config})"