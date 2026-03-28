"""
Base LLM implementation using template pattern.

This module provides the base class for LLM implementations in the agent system.
"""

from abc import ABC, abstractmethod
from typing import Dict, Any, Optional, List
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class LLM(ABC):
    """Abstract base class for LLM implementations using template pattern."""

    def __init__(self, name: str, config: Optional[Dict[str, Any]] = None):
        """
        Initialize the LLM.

        Args:
            name: Name of the LLM
            config: Configuration dictionary
        """
        self.name = name
        self.config = config or {}
        self._setup()

    def _setup(self) -> None:
        """Setup method called during initialization."""
        logger.info(f"Setting up LLM: {self.name}")
        self._initialize_llm()

    @abstractmethod
    def _initialize_llm(self) -> None:
        """Initialize LLM components - must be implemented by subclasses."""
        pass

    @abstractmethod
    def generate(self, prompt: str, **kwargs) -> str:
        """
        Generate text using the LLM.

        Args:
            prompt: Input prompt for text generation
            **kwargs: Additional parameters for generation

        Returns:
            Generated text
        """
        pass

    @abstractmethod
    def chat(self, messages: List[Dict[str, str]], **kwargs) -> Dict[str, Any]:
        """
        Have a conversation with the LLM.

        Args:
            messages: List of message dictionaries with 'role' and 'content'
            **kwargs: Additional parameters for chat

        Returns:
            Dictionary containing the response
        """
        pass

    def __str__(self) -> str:
        return f"LLM(name='{self.name}')"

    def __repr__(self) -> str:
        return f"LLM(name='{self.name}', config={self.config})"