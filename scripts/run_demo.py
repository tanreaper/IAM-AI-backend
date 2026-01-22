"""Demo script for investor presentation."""

import sys
from pathlib import Path

# Add parent directory to path
sys.path.append(str(Path(__file__).parent.parent))

from adapters.factory import AdapterFactory, AdapterType
from agents.orchestrator import OrchestratorAgent
from rag.knowledge_base import IAMKnowledgeBase


def print_section(title):
    """Print a section header."""
    print("\n" + "=" * 60)
    print(f" {title}")
    print("=" * 60)


def demo_onboarding():
    """Demo user onboarding."""
    print_section("DEMO 1: Employee Onboarding")

    # Initialize components
    identity_store = AdapterFactory.get_identity_store(AdapterType.SIMULATOR)
    ticket_store = AdapterFactory.get_ticket_store(AdapterType.SIMULATOR)
    document_store = AdapterFactory.get_document_store(AdapterType.SIMULATOR)
    knowledge_base = IAMKnowledgeBase()

    # Create orchestrator
    orchestrator = OrchestratorAgent(
        identity_store=identity_store,
        ticket_store=ticket_store,
        document_store=document_store,
        knowledge_base=knowledge_base
    )

    print("\nUser Input: 'Onboard John Smith as a Data Engineer in Analytics, reporting to Jane Doe'")

    # Process onboarding
    result = orchestrator.onboard_user(
        name="John Smith",
        email="john.smith@company.com",
        department="Data & Analytics",
        role="Data Engineer",
        manager_id="usr_0010"
    )

    print(f"\n✓ Created user: {result['user_id']}")
    print(f"✓ Status: {result['message']}")
    print("\nNext steps would include:")
    print("- Provision birthright access (Email, Slack, Jira, GitHub)")
    print("- Create tickets for privileged access (Production DB, AWS)")
    print("- Generate onboarding documentation")


def demo_access_review():
    """Demo access review."""
    print_section("DEMO 2: Access Review")

    # Initialize components
    identity_store = AdapterFactory.get_identity_store(AdapterType.SIMULATOR)
    ticket_store = AdapterFactory.get_ticket_store(AdapterType.SIMULATOR)
    document_store = AdapterFactory.get_document_store(AdapterType.SIMULATOR)
    knowledge_base = IAMKnowledgeBase()

    # Create orchestrator
    orchestrator = OrchestratorAgent(
        identity_store=identity_store,
        ticket_store=ticket_store,
        document_store=document_store,
        knowledge_base=knowledge_base
    )

    print("\nUser Input: 'Review Sarah's access - she moved from Engineering to Sales'")

    response, sources = orchestrator.chat(
        "Review access for user usr_0001 who moved from Engineering to Sales"
    )

    print(f"\nAI Response: {response[:500]}...")
    print("\nRecommendations would include:")
    print("- Remove: GitHub Developer, AWS Console access")
    print("- Add: Salesforce CRM, HubSpot access")
    print("- Review: Any shared drive permissions")


def demo_natural_language():
    """Demo natural language query."""
    print_section("DEMO 3: Natural Language Query")

    # Initialize components
    identity_store = AdapterFactory.get_identity_store(AdapterType.SIMULATOR)
    ticket_store = AdapterFactory.get_ticket_store(AdapterType.SIMULATOR)
    document_store = AdapterFactory.get_document_store(AdapterType.SIMULATOR)
    knowledge_base = IAMKnowledgeBase()

    # Create orchestrator
    orchestrator = OrchestratorAgent(
        identity_store=identity_store,
        ticket_store=ticket_store,
        document_store=document_store,
        knowledge_base=knowledge_base
    )

    queries = [
        "What access should a new Sales Rep get?",
        "Can a contractor have production database access?",
        "Who has access to financial systems?"
    ]

    for query in queries:
        print(f"\nUser: {query}")
        response, sources = orchestrator.chat(query)
        print(f"AI: {response[:300]}...")


def main():
    """Run the demo."""
    print("\n" + "🤖" * 30)
    print(" PRIVATE AI FOR IAM - INVESTOR DEMO")
    print("🤖" * 30)

    print("\nThis demo showcases an AI-powered Identity & Access Management system")
    print("that understands natural language and automates IAM workflows.")

    try:
        demo_onboarding()
        demo_access_review()
        demo_natural_language()
    except Exception as e:
        print(f"\n⚠ Demo error: {e}")
        print("Make sure to:")
        print("1. Run 'python scripts/seed_data.py' first")
        print("2. Run 'python scripts/index_knowledge_base.py'")
        print("3. Ensure Ollama is running with llama3.1 model")

    print_section("KEY BENEFITS")
    print("""
1. 🚀 IMMEDIATE VALUE: Pre-built templates for common roles
2. 🔒 PRIVACY-FIRST: All AI processing happens locally
3. 📚 LEARNS FROM HISTORY: Every decision improves the system
4. 🔌 PLUGGABLE: Works with existing tools (Okta, ServiceNow, etc.)
5. 💬 NATURAL LANGUAGE: No training required for users
    """)

    print("\nThank you for watching! 🙏")


if __name__ == "__main__":
    main()