"""
Main agent implementation using template pattern.

This module implements the core agent functionality following the template design pattern.
"""

from abc import ABC, abstractmethod
from typing import Dict, Any, Optional
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class Agent(ABC):
    """Abstract base class for agent implementations using template pattern."""

    def __init__(self, name: str, config: Optional[Dict[str, Any]] = None):
        """
        Initialize the agent.

        Args:
            name: Name of the agent
            config: Configuration dictionary
        """
        self.name = name
        self.config = config or {}
        self._setup()

    def _setup(self) -> None:
        """Setup method called during initialization."""
        logger.info(f"Setting up agent: {self.name}")
        self._initialize_components()

    @abstractmethod
    def _initialize_components(self) -> None:
        """Initialize agent components - must be implemented by subclasses."""
        pass

    @abstractmethod
    def execute(self, task: str) -> Dict[str, Any]:
        """
        Execute a task using the template pattern.

        Args:
            task: Task to execute

        Returns:
            Dictionary containing execution results
        """
        pass

    def __str__(self) -> str:
        return f"Agent(name='{self.name}')"

    def __repr__(self) -> str:
        return f"Agent(name='{self.name}', config={self.config})"