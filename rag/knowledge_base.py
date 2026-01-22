"""RAG knowledge base for IAM data."""

import chromadb
from chromadb.config import Settings
from typing import List, Dict, Optional
import hashlib


class IAMKnowledgeBase:
    """RAG knowledge base for IAM data."""

    def __init__(
        self,
        ollama_base_url: str = "http://localhost:11434",
        persist_directory: str = "./data/chroma"
    ):
        # Initialize ChromaDB with persistence
        self.client = chromadb.PersistentClient(
            path=persist_directory,
            settings=Settings(anonymized_telemetry=False)
        )

        # Ollama embedding function
        self.embedding_fn = chromadb.utils.embedding_functions.OllamaEmbeddingFunction(
            url=f"{ollama_base_url}/api/embeddings",
            model_name="nomic-embed-text"
        )

        # Create/get collections
        self.collections = {
            "entitlements": self._get_or_create_collection("entitlements"),
            "roles": self._get_or_create_collection("roles"),
            "policies": self._get_or_create_collection("policies"),
            "decisions": self._get_or_create_collection("decisions")
        }

    def _get_or_create_collection(self, name: str):
        return self.client.get_or_create_collection(
            name=name,
            embedding_function=self.embedding_fn
        )

    def _generate_id(self, content: str) -> str:
        return hashlib.md5(content.encode()).hexdigest()[:12]

    def index_entitlement(self, entitlement: Dict):
        """Index an entitlement into the knowledge base."""
        text = f"""
        Entitlement: {entitlement['name']}
        ID: {entitlement['id']}
        Description: {entitlement['description']}
        System: {entitlement['system']}
        Risk Level: {entitlement['risk_level']}
        Typical Roles: {', '.join(entitlement.get('typical_roles', []))}
        Requires Approval: {entitlement.get('requires_approval', True)}
        """

        self.collections["entitlements"].upsert(
            ids=[entitlement['id']],
            documents=[text],
            metadatas=[{
                "id": entitlement['id'],
                "name": entitlement['name'],
                "risk_level": entitlement['risk_level'],
                "system": entitlement['system']
            }]
        )

    def index_decision(self, decision: Dict):
        """Index a historical access decision."""
        text = f"""
        Access Decision Record
        Ticket: {decision['ticket_id']}
        Date: {decision['decided_at']}
        Requestor Role: {decision['requestor_role']}
        Department: {decision['requestor_department']}
        Requested Access: {decision['requested_entitlement_name']}
        Risk Level: {decision['risk_level']}
        Decision: {decision['outcome'].upper()}
        Reason: {decision['reason']}
        Exception: {'Yes' if decision.get('was_exception') else 'No'}
        """

        self.collections["decisions"].upsert(
            ids=[decision['id']],
            documents=[text],
            metadatas=[{
                "ticket_id": decision['ticket_id'],
                "outcome": decision['outcome'],
                "risk_level": decision['risk_level'],
                "requestor_role": decision['requestor_role']
            }]
        )

    def index_role(self, role: Dict):
        """Index a role template."""
        text = f"""
        Role: {role['role_name']}
        Department: {role['department']}
        Description: {role['description']}

        Birthright Access (auto-granted):
        {chr(10).join('- ' + e for e in role.get('birthright_entitlements', []))}

        Requestable Access (requires approval):
        {chr(10).join('- ' + e for e in role.get('requestable_entitlements', []))}

        Prohibited Access (never allowed):
        {chr(10).join('- ' + e for e in role.get('prohibited_entitlements', []))}
        """

        self.collections["roles"].upsert(
            ids=[role['role_name'].lower().replace(' ', '_')],
            documents=[text],
            metadatas=[{
                "role_name": role['role_name'],
                "department": role['department']
            }]
        )

    def index_policy(self, policy: Dict):
        """Index an IAM policy."""
        text = f"""
        Policy: {policy['name']}
        ID: {policy['id']}
        Type: {policy['policy_type']}

        Description: {policy['description']}

        Rule: {policy['rule']}

        Enforcement: {policy['enforcement']}
        Compliance: {', '.join(policy.get('compliance_frameworks', []))}
        """

        self.collections["policies"].upsert(
            ids=[policy['id']],
            documents=[text],
            metadatas=[{
                "id": policy['id'],
                "name": policy['name'],
                "policy_type": policy['policy_type'],
                "enforcement": policy['enforcement']
            }]
        )

    def search(
        self,
        query: str,
        collections: List[str] = None,
        top_k: int = 5,
        filters: Dict = None
    ) -> List[Dict]:
        """Search across collections."""
        if collections is None:
            collections = list(self.collections.keys())

        all_results = []

        for collection_name in collections:
            collection = self.collections[collection_name]

            query_params = {
                "query_texts": [query],
                "n_results": top_k
            }

            if filters:
                query_params["where"] = filters

            results = collection.query(**query_params)

            for i, doc in enumerate(results['documents'][0]):
                all_results.append({
                    "collection": collection_name,
                    "content": doc,
                    "metadata": results['metadatas'][0][i],
                    "distance": results['distances'][0][i] if 'distances' in results else 0
                })

        # Sort by relevance (lower distance = more relevant)
        all_results.sort(key=lambda x: x['distance'])

        return all_results[:top_k]

    def build_context(self, query: str, top_k: int = 5) -> str:
        """Build context string for LLM prompt."""
        results = self.search(query, top_k=top_k)

        context_parts = []
        for i, result in enumerate(results, 1):
            context_parts.append(f"""
--- Source {i} ({result['collection']}) ---
{result['content']}
""")

        return "\n".join(context_parts)