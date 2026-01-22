"""Base class for all agents."""

from abc import ABC, abstractmethod
from typing import List, Dict, Any, Optional
import ollama

from rag.knowledge_base import IAMKnowledgeBase


class BaseAgent(ABC):
    """Base class for all agents."""

    def __init__(
        self,
        name: str,
        description: str,
        llm_model: str = "llama3.1",
        knowledge_base: Optional[IAMKnowledgeBase] = None
    ):
        self.name = name
        self.description = description
        self.llm_model = llm_model
        self.kb = knowledge_base
        self.tools = self._register_tools()

    @abstractmethod
    def _register_tools(self) -> List[Dict]:
        """Register tools available to this agent."""
        pass

    @abstractmethod
    def _get_system_prompt(self) -> str:
        """Get the system prompt for this agent."""
        pass

    def _call_llm(self, messages: List[Dict], use_tools: bool = True) -> str:
        """Call the LLM with messages."""
        response = ollama.chat(
            model=self.llm_model,
            messages=messages,
            tools=self.tools if use_tools else None
        )
        return response['message']['content']

    def _get_rag_context(self, query: str) -> str:
        """Get RAG context for a query."""
        if self.kb:
            return self.kb.build_context(query)
        return ""

    def process(self, request: str, context: Dict = None) -> Dict:
        """Process a request and return response."""
        # Get RAG context
        rag_context = self._get_rag_context(request)

        # Build messages
        messages = [
            {"role": "system", "content": self._get_system_prompt()},
            {"role": "system", "content": f"Context from knowledge base:\n{rag_context}"},
            {"role": "user", "content": request}
        ]

        # Add conversation context if provided
        if context and "history" in context:
            messages = messages[:1] + context["history"] + messages[1:]

        # Call LLM
        response = self._call_llm(messages)

        return {
            "agent": self.name,
            "response": response,
            "sources": rag_context
        }