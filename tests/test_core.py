"""
Tests for the core agent functionality.

This module contains unit tests for the agent implementation.
"""

import unittest
from src.my_agent.core.main import Agent


class TestAgent(unittest.TestCase):
    """Test cases for the Agent class."""

    def test_agent_initialization(self):
        """Test agent initialization."""
        agent = Agent(name="test_agent")
        self.assertEqual(agent.name, "test_agent")
        self.assertIsInstance(agent.config, dict)

    def test_agent_string_representation(self):
        """Test string representation of agent."""
        agent = Agent(name="test_agent")
        self.assertEqual(str(agent), "Agent(name='test_agent')")
        self.assertEqual(repr(agent), "Agent(name='test_agent', config={})")


if __name__ == "__main__":
    unittest.main()