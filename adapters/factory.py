"""Factory for creating adapter instances."""

from enum import Enum
from typing import Optional, Dict

from adapters.interfaces import IIdentityStore, ITicketSystem, IDocumentStore


class AdapterType(Enum):
    SIMULATOR = "simulator"
    OKTA = "okta"
    AZURE_AD = "azure_ad"
    SERVICENOW = "servicenow"
    JIRA = "jira"
    CONFLUENCE = "confluence"
    NOTION = "notion"


class AdapterFactory:
    """Factory for creating adapter instances."""

    @staticmethod
    def get_identity_store(
        adapter_type: AdapterType = AdapterType.SIMULATOR,
        config: Optional[Dict] = None
    ) -> IIdentityStore:
        """Get an identity store implementation."""

        if adapter_type == AdapterType.SIMULATOR:
            from adapters.simulators.sqlite_identity_store import SQLiteIdentityStore
            db_path = config.get("db_path", "data/iam.db") if config else "data/iam.db"
            return SQLiteIdentityStore(db_path)

        elif adapter_type == AdapterType.OKTA:
            from adapters.integrations.okta import OktaIdentityStore
            return OktaIdentityStore(
                domain=config["domain"],
                api_token=config["api_token"]
            )

        elif adapter_type == AdapterType.AZURE_AD:
            from adapters.integrations.azure_ad import AzureADIdentityStore
            return AzureADIdentityStore(**config)

        raise ValueError(f"Unknown identity store type: {adapter_type}")

    @staticmethod
    def get_ticket_store(
        adapter_type: AdapterType = AdapterType.SIMULATOR,
        config: Optional[Dict] = None
    ) -> ITicketSystem:
        """Get a ticket system implementation."""

        if adapter_type == AdapterType.SIMULATOR:
            from adapters.simulators.sqlite_ticket_store import SQLiteTicketStore
            db_path = config.get("db_path", "data/iam.db") if config else "data/iam.db"
            return SQLiteTicketStore(db_path)

        elif adapter_type == AdapterType.SERVICENOW:
            from adapters.integrations.servicenow import ServiceNowTicketStore
            return ServiceNowTicketStore(**config)

        elif adapter_type == AdapterType.JIRA:
            from adapters.integrations.jira import JiraTicketStore
            return JiraTicketStore(**config)

        raise ValueError(f"Unknown ticket store type: {adapter_type}")

    @staticmethod
    def get_document_store(
        adapter_type: AdapterType = AdapterType.SIMULATOR,
        config: Optional[Dict] = None
    ) -> IDocumentStore:
        """Get a document store implementation."""

        if adapter_type == AdapterType.SIMULATOR:
            from adapters.simulators.markdown_doc_store import MarkdownDocStore
            docs_path = config.get("docs_path", "docs/") if config else "docs/"
            return MarkdownDocStore(docs_path)

        elif adapter_type == AdapterType.CONFLUENCE:
            from adapters.integrations.confluence import ConfluenceDocStore
            return ConfluenceDocStore(**config)

        elif adapter_type == AdapterType.NOTION:
            from adapters.integrations.notion import NotionDocStore
            return NotionDocStore(**config)

        raise ValueError(f"Unknown document store type: {adapter_type}")