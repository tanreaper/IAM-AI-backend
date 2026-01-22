# Private AI for IAM - Implementation Document

**Version:** 1.0

**Author:** Saptarshi Paul

**Last Updated:** January 2025

**Status:** In Development

---

## Table of Contents

1. [Executive Summary](https://claude.ai/chat/24b15438-677e-4e6a-ae4f-b43811631d76#1-executive-summary)
2. [Project Overview](https://claude.ai/chat/24b15438-677e-4e6a-ae4f-b43811631d76#2-project-overview)
3. [Architecture](https://claude.ai/chat/24b15438-677e-4e6a-ae4f-b43811631d76#3-architecture)
4. [Technology Stack](https://claude.ai/chat/24b15438-677e-4e6a-ae4f-b43811631d76#4-technology-stack)
5. [Folder Structure](https://claude.ai/chat/24b15438-677e-4e6a-ae4f-b43811631d76#5-folder-structure)
6. [Data Models](https://claude.ai/chat/24b15438-677e-4e6a-ae4f-b43811631d76#6-data-models)
7. [Adapter Layer (Pluggable Architecture)](https://claude.ai/chat/24b15438-677e-4e6a-ae4f-b43811631d76#7-adapter-layer-pluggable-architecture)
8. [RAG System](https://claude.ai/chat/24b15438-677e-4e6a-ae4f-b43811631d76#8-rag-system)
9. [Multi-Agent System](https://claude.ai/chat/24b15438-677e-4e6a-ae4f-b43811631d76#9-multi-agent-system)
10. [API Specification](https://claude.ai/chat/24b15438-677e-4e6a-ae4f-b43811631d76#10-api-specification)
11. [Implementation Phases (MVPs)](https://claude.ai/chat/24b15438-677e-4e6a-ae4f-b43811631d76#11-implementation-phases-mvps)
12. [Setup &amp; Installation](https://claude.ai/chat/24b15438-677e-4e6a-ae4f-b43811631d76#12-setup--installation)
13. [Task Assignments](https://claude.ai/chat/24b15438-677e-4e6a-ae4f-b43811631d76#13-task-assignments)
14. [Testing Strategy](https://claude.ai/chat/24b15438-677e-4e6a-ae4f-b43811631d76#14-testing-strategy)
15. [Future Roadmap](https://claude.ai/chat/24b15438-677e-4e6a-ae4f-b43811631d76#15-future-roadmap)
16. [Appendix](https://claude.ai/chat/24b15438-677e-4e6a-ae4f-b43811631d76#16-appendix)

---

## 1. Executive Summary

### 1.1 Problem Statement

Organizations face significant challenges in Identity & Access Management (IAM):

* **Fragmented Tools:** Identity providers (Okta, Azure AD), ticketing systems (ServiceNow, Jira), and documentation tools (Confluence) operate in silos
* **Manual Processes:** Access requests, approvals, and reviews are labor-intensive
* **Compliance Burden:** Audit trails are scattered, making compliance reporting difficult
* **Tribal Knowledge:** Access decisions depend on institutional knowledge that isn't documented
* **No AI Integration:** Existing IGA tools don't leverage AI for intelligent recommendations

### 1.2 Solution

**Private AI for IAM** is an AI-powered orchestration layer that:

1. **Unifies** identity lifecycle, access control, ticketing, and documentation
2. **Automates** routine access decisions using AI with RAG (Retrieval Augmented Generation)
3. **Learns** from historical decisions to provide intelligent recommendations
4. **Maintains Privacy** by running entirely on local infrastructure (Ollama + local LLMs)
5. **Integrates** with existing enterprise tools via pluggable adapters

### 1.3 Project Objectives

| Objective           | Description                                                 |
| ------------------- | ----------------------------------------------------------- |
| **Learning**  | Teach multi-agent AI systems and LLM integration            |
| **Product**   | Build a viable product for enterprise IAM automation        |
| **Portfolio** | Create a demonstrable project for team members' resumes     |
| **Revenue**   | Potential to commercialize as "Private AI for IAM" solution |

### 1.4 Key Differentiators

* **Privacy-First:** All AI processing happens locally - no data sent to external services
* **No Clean Data Required:** LLM-powered extraction from messy organizational data
* **Day-One Value:** Industry templates provide immediate utility
* **Gets Smarter Over Time:** Every decision improves the system (data flywheel)

---

## 2. Project Overview

### 2.1 What the System Does

```
┌─────────────────────────────────────────────────────────────────────────┐
│                         USER INTERACTIONS                               │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  "Onboard John Smith as a Data Engineer"                               │
│  "What access should a new Sales Rep get?"                             │
│  "Does Sarah have too much access compared to her peers?"              │
│  "Create an access request for BigQuery Admin for the analytics team"  │
│  "Prepare our Q4 access certification report"                          │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────────────┐
│                      PRIVATE AI FOR IAM                                 │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐   │
│  │  Lifecycle  │  │   Access    │  │  Ticketing  │  │Documentation│   │
│  │   Agent     │  │   Agent     │  │   Agent     │  │   Agent     │   │
│  └─────────────┘  └─────────────┘  └─────────────┘  └─────────────┘   │
│         │               │               │               │              │
│         └───────────────┴───────────────┴───────────────┘              │
│                                 │                                       │
│                    ┌────────────┴────────────┐                         │
│                    │    RAG Knowledge Base   │                         │
│                    │  (Entitlements, Roles,  │                         │
│                    │   Policies, Decisions)  │                         │
│                    └─────────────────────────┘                         │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────────────┐
│                      ENTERPRISE SYSTEMS                                 │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐   │
│  │   Identity  │  │   Ticket    │  │  Document   │  │    Audit    │   │
│  │   Provider  │  │   System    │  │    Store    │  │     Log     │   │
│  │             │  │             │  │             │  │             │   │
│  │ Okta/Azure/ │  │ ServiceNow/ │  │ Confluence/ │  │   SIEM/     │   │
│  │ Simulator   │  │ Jira/Sim    │  │ Notion/Sim  │  │   Splunk    │   │
│  └─────────────┘  └─────────────┘  └─────────────┘  └─────────────┘   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### 2.2 Core Capabilities

| Capability                              | Description                                                             |
| --------------------------------------- | ----------------------------------------------------------------------- |
| **Identity Lifecycle Management** | Automate Joiner/Mover/Leaver/Rejoiner processes                         |
| **Intelligent Access Control**    | AI-driven entitlement recommendations based on role, peers, and history |
| **Automated Ticketing**           | Create, route, and process access request tickets                       |
| **Self-Documenting Audit**        | Auto-generate compliance documentation and audit trails                 |
| **Natural Language Interface**    | Interact with the system using plain English                            |

### 2.3 Use Cases

#### Use Case 1: Employee Onboarding

```
User: "Onboard John Smith as a Data Engineer in the Analytics team, 
       reporting to Jane Doe, starting Monday"

System:
1. Creates user in identity store
2. Queries RAG for Data Engineer birthright access
3. Auto-provisions low-risk entitlements (GitHub, Jira, Slack)
4. Creates tickets for medium/high-risk access requiring approval
5. Documents all actions in audit trail
6. Responds: "Created John Smith (usr_0051). Provisioned 4 birthright 
   entitlements. Created 2 tickets for manager approval: IAM-2025-00042 
   (BigQuery Editor), IAM-2025-00043 (AWS Console)."
```

#### Use Case 2: Access Review

```
User: "Review Sarah's access - she moved from Engineering to Sales last month"

System:
1. Retrieves Sarah's current entitlements
2. Compares to Sales role template
3. Compares to Sales team peers
4. Identifies access to remove (GitHub Admin, AWS Console)
5. Identifies access to add (Salesforce, HubSpot)
6. Responds with recommendations and creates tickets if approved
```

#### Use Case 3: Compliance Query

```
User: "Who has access to production databases and when was it last reviewed?"

System:
1. Searches entitlement catalog for production DB access
2. Retrieves all users with those entitlements
3. Checks last certification date
4. Flags users with stale certifications
5. Generates compliance report
```

---

## 3. Architecture

### 3.1 High-Level Architecture

```
┌─────────────────────────────────────────────────────────────────────────┐
│                           PRESENTATION LAYER                            │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│    ┌──────────────┐    ┌──────────────┐    ┌──────────────┐            │
│    │   FastAPI    │    │     CLI      │    │   Future:    │            │
│    │   REST API   │    │    Chat      │    │   Web UI     │            │
│    └──────────────┘    └──────────────┘    └──────────────┘            │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────────────┐
│                           APPLICATION LAYER                             │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│    ┌────────────────────────────────────────────────────────────┐      │
│    │                   ORCHESTRATOR AGENT                        │      │
│    │         (Routes requests, maintains conversation)           │      │
│    └────────────────────────────────────────────────────────────┘      │
│                                    │                                    │
│           ┌────────────────────────┼────────────────────────┐          │
│           │                        │                        │          │
│           ▼                        ▼                        ▼          │
│    ┌─────────────┐          ┌─────────────┐          ┌─────────────┐  │
│    │  Lifecycle  │          │   Access    │          │  Ticketing  │  │
│    │   Agent     │          │   Agent     │          │   Agent     │  │
│    └─────────────┘          └─────────────┘          └─────────────┘  │
│           │                        │                        │          │
│           └────────────────────────┼────────────────────────┘          │
│                                    │                                    │
│                                    ▼                                    │
│    ┌────────────────────────────────────────────────────────────┐      │
│    │                   DOCUMENTATION AGENT                       │      │
│    │              (Generates audit trails, reports)              │      │
│    └────────────────────────────────────────────────────────────┘      │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────────────┐
│                           INTELLIGENCE LAYER                            │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│    ┌──────────────────────┐    ┌──────────────────────────────┐        │
│    │    Ollama (LLM)      │    │      RAG Knowledge Base      │        │
│    │                      │    │                              │        │
│    │  • Llama 3.1         │    │  • Entitlements Collection   │        │
│    │  • Mistral           │    │  • Roles Collection          │        │
│    │  • Qwen              │    │  • Policies Collection       │        │
│    │                      │    │  • Decisions Collection      │        │
│    └──────────────────────┘    └──────────────────────────────┘        │
│                                           │                             │
│                                           ▼                             │
│                                ┌──────────────────────┐                │
│                                │  ChromaDB (Vectors)  │                │
│                                └──────────────────────┘                │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────────────┐
│                            ADAPTER LAYER                                │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│    ┌────────────────────────────────────────────────────────────┐      │
│    │                      INTERFACES                             │      │
│    │   IIdentityStore    ITicketSystem    IDocumentStore        │      │
│    └────────────────────────────────────────────────────────────┘      │
│                                    │                                    │
│           ┌────────────────────────┼────────────────────────┐          │
│           │                        │                        │          │
│           ▼                        ▼                        ▼          │
│    ┌─────────────┐          ┌─────────────┐          ┌─────────────┐  │
│    │ SIMULATORS  │          │ SIMULATORS  │          │ SIMULATORS  │  │
│    │   SQLite    │          │   SQLite    │          │  Markdown   │  │
│    └─────────────┘          └─────────────┘          └─────────────┘  │
│           │                        │                        │          │
│           ▼                        ▼                        ▼          │
│    ┌─────────────┐          ┌─────────────┐          ┌─────────────┐  │
│    │ REAL (Future)│         │ REAL (Future)│         │ REAL (Future)│ │
│    │ Okta/Azure  │          │ ServiceNow  │          │ Confluence  │  │
│    └─────────────┘          └─────────────┘          └─────────────┘  │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────────────┐
│                            DATA LAYER                                   │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│    ┌──────────────┐    ┌──────────────┐    ┌──────────────┐            │
│    │    SQLite    │    │   ChromaDB   │    │  Markdown    │            │
│    │  (Simulator) │    │  (Vectors)   │    │   Files      │            │
│    └──────────────┘    └──────────────┘    └──────────────┘            │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

### 3.2 Component Interactions

```
┌─────────────────────────────────────────────────────────────────────────┐
│                    REQUEST FLOW: User Onboarding                        │
└─────────────────────────────────────────────────────────────────────────┘

User: "Onboard John as Data Engineer"
                    │
                    ▼
            ┌───────────────┐
            │  FastAPI      │ POST /agent/onboard
            │  Endpoint     │
            └───────┬───────┘
                    │
                    ▼
            ┌───────────────┐
            │ Orchestrator  │ Parse intent → ONBOARDING
            │    Agent      │ Extract: name, role, dept
            └───────┬───────┘
                    │
        ┌───────────┴───────────┐
        ▼                       ▼
┌───────────────┐       ┌───────────────┐
│   Lifecycle   │       │    Access     │
│    Agent      │       │    Agent      │
│               │       │               │
│ 1. Create user│       │ 1. Query RAG  │
│ 2. Set status │       │ 2. Get role   │
│    = active   │       │    template   │
│               │       │ 3. Compare to │
│               │       │    peers      │
└───────┬───────┘       └───────┬───────┘
        │                       │
        │               ┌───────┴───────┐
        │               │    RAG KB     │
        │               │               │
        │               │ "Data Engineer│
        │               │  birthright:  │
        │               │  ENT-001,002" │
        │               └───────────────┘
        │                       │
        └───────────┬───────────┘
                    ▼
            ┌───────────────┐
            │   Ticketing   │
            │    Agent      │
            │               │
            │ 1. Auto-grant │
            │    low-risk   │
            │ 2. Create     │
            │    tickets for│
            │    high-risk  │
            └───────┬───────┘
                    │
                    ▼
            ┌───────────────┐
            │Documentation  │
            │    Agent      │
            │               │
            │ 1. Log all    │
            │    actions    │
            │ 2. Generate   │
            │    audit doc  │
            └───────┬───────┘
                    │
                    ▼
            ┌───────────────┐
            │   Response    │
            │               │
            │ "Created user │
            │  usr_0051.    │
            │  Provisioned  │
            │  4 access.    │
            │  Created 2    │
            │  tickets."    │
            └───────────────┘
```

---

## 4. Technology Stack

### 4.1 Core Technologies

| Component                     | Technology               | Rationale                    |
| ----------------------------- | ------------------------ | ---------------------------- |
| **Language**            | Python 3.11+             | Industry standard for AI/ML  |
| **API Framework**       | FastAPI                  | Modern, async, auto-docs     |
| **LLM Runtime**         | Ollama                   | Local LLM hosting, privacy   |
| **LLM Models**          | Llama 3.1, Mistral, Qwen | Open source, runs locally    |
| **Embeddings**          | nomic-embed-text         | Good quality, runs in Ollama |
| **Vector Database**     | ChromaDB                 | Embedded, no server needed   |
| **Relational Database** | SQLite                   | Simple, file-based, portable |
| **Agent Framework**     | Google ADK / LangGraph   | Structured agent development |

### 4.2 Python Dependencies

```
# requirements.txt

# API
fastapi==0.109.0
uvicorn==0.27.0
pydantic==2.5.3
pydantic-settings==2.1.0

# LLM & AI
langchain==0.1.0
langchain-community==0.0.10
chromadb==0.4.22
ollama==0.1.6

# Database
sqlalchemy==2.0.25  # Optional: ORM layer

# Utilities
python-dotenv==1.0.0
faker==22.0.0  # For seed data
httpx==0.26.0  # For async HTTP

# Testing
pytest==7.4.4
pytest-asyncio==0.23.3

# Development
black==24.1.0
isort==5.13.2
mypy==1.8.0
```

### 4.3 Infrastructure Requirements

```
┌─────────────────────────────────────────────────────────────────────────┐
│                    MINIMUM REQUIREMENTS (Development)                   │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  CPU:     4 cores                                                       │
│  RAM:     16 GB (8 GB for Ollama, 8 GB for app)                        │
│  Storage: 20 GB (models + data)                                         │
│  GPU:     Optional (CPU inference works, slower)                        │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────────┐
│                    RECOMMENDED (Production)                             │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  CPU:     8+ cores                                                      │
│  RAM:     32 GB                                                         │
│  Storage: 100 GB SSD                                                    │
│  GPU:     NVIDIA with 8+ GB VRAM (for faster inference)                │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## 5. Folder Structure

```
private-ai-iam/
│
├── README.md                        # Project overview
├── IMPLEMENTATION_DOCUMENT.md       # This document
├── requirements.txt                 # Python dependencies
├── .env.example                     # Environment variables template
├── .gitignore                       # Git ignore rules
│
├── main.py                          # Application entry point
│
├── api/                             # FastAPI REST API
│   ├── __init__.py
│   ├── app.py                       # FastAPI app initialization
│   ├── dependencies.py              # Dependency injection
│   ├── routes/
│   │   ├── __init__.py
│   │   ├── agent.py                 # /agent/* endpoints
│   │   ├── users.py                 # /users/* endpoints
│   │   ├── entitlements.py          # /entitlements/* endpoints
│   │   ├── tickets.py               # /tickets/* endpoints
│   │   └── rag.py                   # /rag/* endpoints
│   └── schemas/
│       ├── __init__.py
│       ├── agent_schemas.py         # Request/response models
│       ├── user_schemas.py
│       ├── ticket_schemas.py
│       └── rag_schemas.py
│
├── config/
│   ├── __init__.py
│   └── settings.py                  # Application configuration
│
├── models/
│   ├── __init__.py
│   └── iam_models.py                # Data classes (User, Entitlement, etc.)
│
├── adapters/
│   ├── __init__.py
│   ├── interfaces.py                # Abstract interfaces
│   ├── factory.py                   # Adapter factory
│   ├── simulators/
│   │   ├── __init__.py
│   │   ├── sqlite_identity_store.py
│   │   ├── sqlite_ticket_store.py
│   │   └── markdown_doc_store.py
│   └── integrations/                # Future: Real integrations
│       ├── __init__.py
│       ├── okta.py
│       ├── azure_ad.py
│       ├── servicenow.py
│       ├── jira.py
│       └── confluence.py
│
├── rag/
│   ├── __init__.py
│   ├── knowledge_base.py            # ChromaDB setup, collections
│   ├── indexer.py                   # Index documents into RAG
│   └── retriever.py                 # Search and retrieve context
│
├── agents/
│   ├── __init__.py
│   ├── base_agent.py                # Base agent class
│   ├── orchestrator.py              # Main routing agent
│   ├── lifecycle_agent.py           # JML operations
│   ├── access_agent.py              # Entitlement recommendations
│   ├── ticketing_agent.py           # Ticket management
│   └── documentation_agent.py       # Audit documentation
│
├── scripts/
│   ├── seed_data.py                 # Generate test data
│   ├── index_knowledge_base.py      # Load data into RAG
│   └── run_demo.py                  # Investor demo script
│
├── data/                            # Runtime data (gitignored)
│   ├── iam.db                       # SQLite database
│   ├── chroma/                      # ChromaDB persistence
│   ├── users.json                   # Seed data
│   ├── entitlements.json
│   ├── decisions.json
│   └── policies.json
│
├── docs/                            # Generated documents
│   └── .gitkeep
│
├── tests/
│   ├── __init__.py
│   ├── conftest.py                  # Pytest fixtures
│   ├── test_models.py
│   ├── test_adapters.py
│   ├── test_rag.py
│   ├── test_agents.py
│   └── test_api.py
│
└── notebooks/                       # Jupyter notebooks
    ├── 01_explore_ollama.ipynb
    ├── 02_test_rag.ipynb
    └── 03_agent_demo.ipynb
```

---

## 6. Data Models

### 6.1 Overview

```
┌─────────────────────────────────────────────────────────────────────────┐
│                         DATA MODEL RELATIONSHIPS                        │
└─────────────────────────────────────────────────────────────────────────┘

┌─────────────┐         ┌─────────────────┐         ┌─────────────┐
│    User     │────────▶│ UserEntitlement │◀────────│ Entitlement │
│             │   1:N   │                 │   N:1   │             │
│ • id        │         │ • user_id       │         │ • id        │
│ • email     │         │ • entitlement_id│         │ • name      │
│ • name      │         │ • granted_at    │         │ • risk_level│
│ • department│         │ • granted_by    │         │ • system    │
│ • role      │         │ • justification │         │             │
│ • status    │         │ • ticket_id     │         │             │
└─────────────┘         └─────────────────┘         └─────────────┘
      │                                                    │
      │                                                    │
      │ 1:N                                               │
      ▼                                                    │
┌─────────────┐         ┌─────────────────┐              │
│   Ticket    │────────▶│ AccessDecision  │◀─────────────┘
│             │   1:1   │                 │
│ • id        │         │ • ticket_id     │
│ • type      │         │ • outcome       │
│ • status    │         │ • reason        │
│ • requestor │         │ • decided_by    │
│ • target    │         │                 │
└─────────────┘         └─────────────────┘

┌─────────────┐         ┌─────────────────┐
│   Policy    │         │  RoleTemplate   │
│             │         │                 │
│ • id        │         │ • role_name     │
│ • name      │         │ • department    │
│ • rule      │         │ • birthright    │
│ • type      │         │ • requestable   │
│ • enforce   │         │ • prohibited    │
└─────────────┘         └─────────────────┘
```

### 6.2 Data Class Definitions

```python
# models/iam_models.py

from dataclasses import dataclass, field
from typing import List, Optional, Dict
from datetime import datetime
from enum import Enum


# ==================== ENUMS ====================

class UserStatus(Enum):
    ACTIVE = "active"
    INACTIVE = "inactive"
    SUSPENDED = "suspended"
    PENDING = "pending"


class RiskLevel(Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


class TicketStatus(Enum):
    DRAFT = "draft"
    PENDING_APPROVAL = "pending_approval"
    APPROVED = "approved"
    DENIED = "denied"
    CANCELLED = "cancelled"
    EXPIRED = "expired"


class TicketType(Enum):
    ACCESS_REQUEST = "access_request"
    ACCESS_REMOVAL = "access_removal"
    ACCESS_REVIEW = "access_review"
    ROLE_CHANGE = "role_change"
    ONBOARDING = "onboarding"
    OFFBOARDING = "offboarding"


# ==================== CORE MODELS ====================

@dataclass
class User:
    """Represents a user/employee in the organization."""
    id: str
    email: str
    name: str
    department: str
    role: str
    status: UserStatus
    manager_id: Optional[str] = None
    hire_date: Optional[str] = None
    termination_date: Optional[str] = None
    location: Optional[str] = None
    employee_type: str = "FTE"  # FTE, Contractor, Vendor


@dataclass
class Entitlement:
    """Represents a permission/access right."""
    id: str
    name: str
    description: str
    system: str
    risk_level: RiskLevel
    owner: str
    typical_roles: List[str] = field(default_factory=list)
    requires_approval: bool = True
    auto_expire_days: Optional[int] = None
    sod_conflicts: List[str] = field(default_factory=list)


@dataclass
class UserEntitlement:
    """Join table: which user has which entitlement."""
    user_id: str
    entitlement_id: str
    granted_at: str
    granted_by: str
    justification: str
    expires_at: Optional[str] = None
    ticket_id: Optional[str] = None


@dataclass
class Ticket:
    """Access request ticket."""
    id: str
    type: TicketType
    status: TicketStatus
    title: str
    description: str
    requestor_id: str
    target_user_id: str
    entitlement_ids: List[str]
    justification: str
    created_at: str
    updated_at: str
    resolved_at: Optional[str] = None
    assigned_to: Optional[str] = None
    approved_by: Optional[str] = None
    denial_reason: Optional[str] = None
    comments: List[Dict] = field(default_factory=list)


@dataclass
class AccessDecision:
    """Historical record of access decision for RAG."""
    id: str
    ticket_id: str
    requestor_role: str
    requestor_department: str
    requested_entitlement_id: str
    requested_entitlement_name: str
    outcome: str  # "approved" or "denied"
    reason: str
    decided_by: str
    decided_at: str
    risk_level: RiskLevel
    was_exception: bool = False


@dataclass
class Policy:
    """IAM policy/rule."""
    id: str
    name: str
    description: str
    policy_type: str  # "approval", "sod", "restriction"
    rule: str
    enforcement: str  # "hard_block", "warning", "audit_only"
    affected_roles: List[str] = field(default_factory=list)
    affected_entitlements: List[str] = field(default_factory=list)
    compliance_frameworks: List[str] = field(default_factory=list)
    effective_date: str = ""
    owner: str = ""


@dataclass
class RoleTemplate:
    """Defines access template for a job role."""
    role_name: str
    department: str
    description: str
    birthright_entitlements: List[str] = field(default_factory=list)
    requestable_entitlements: List[str] = field(default_factory=list)
    prohibited_entitlements: List[str] = field(default_factory=list)
    typical_manager_role: str = ""
    career_path: List[str] = field(default_factory=list)
```

---

## 7. Adapter Layer (Pluggable Architecture)

### 7.1 Why Adapters?

The adapter pattern allows us to:

* **Develop with simulators** (SQLite, Markdown files)
* **Deploy with real systems** (Okta, ServiceNow, Confluence)
* **Swap implementations** without changing agent code

### 7.2 Interface Definitions

```python
# adapters/interfaces.py

from abc import ABC, abstractmethod
from typing import List, Optional, Dict
from models.iam_models import User, Entitlement, Ticket, UserEntitlement


class IIdentityStore(ABC):
    """Interface for identity providers (Okta, Azure AD, etc.)."""
  
    @abstractmethod
    def get_user(self, user_id: str) -> Optional[User]:
        """Get user by ID."""
        pass
  
    @abstractmethod
    def get_user_by_email(self, email: str) -> Optional[User]:
        """Get user by email."""
        pass
  
    @abstractmethod
    def create_user(self, user: User) -> User:
        """Create a new user."""
        pass
  
    @abstractmethod
    def update_user(self, user_id: str, updates: Dict) -> User:
        """Update user fields."""
        pass
  
    @abstractmethod
    def deactivate_user(self, user_id: str) -> User:
        """Deactivate (offboard) a user."""
        pass
  
    @abstractmethod
    def search_users(self, query: Dict) -> List[User]:
        """Search users by criteria."""
        pass
  
    @abstractmethod
    def get_user_entitlements(self, user_id: str) -> List[Entitlement]:
        """Get all entitlements for a user."""
        pass
  
    @abstractmethod
    def get_peers(self, user_id: str) -> List[User]:
        """Get users in same department and role."""
        pass
  
    @abstractmethod
    def assign_entitlement(self, user_id: str, entitlement_id: str, 
                          granted_by: str, justification: str) -> UserEntitlement:
        """Assign an entitlement to a user."""
        pass
  
    @abstractmethod
    def revoke_entitlement(self, user_id: str, entitlement_id: str) -> bool:
        """Revoke an entitlement from a user."""
        pass


class ITicketSystem(ABC):
    """Interface for ticketing systems (ServiceNow, Jira, etc.)."""
  
    @abstractmethod
    def create_ticket(self, ticket: Ticket) -> Ticket:
        """Create a new ticket."""
        pass
  
    @abstractmethod
    def get_ticket(self, ticket_id: str) -> Optional[Ticket]:
        """Get ticket by ID."""
        pass
  
    @abstractmethod
    def update_ticket(self, ticket_id: str, updates: Dict, updated_by: str) -> Ticket:
        """Update ticket fields."""
        pass
  
    @abstractmethod
    def search_tickets(self, query: Dict) -> List[Ticket]:
        """Search tickets by criteria."""
        pass
  
    @abstractmethod
    def get_pending_approvals(self, approver_id: str) -> List[Ticket]:
        """Get tickets pending approval by a user."""
        pass
  
    @abstractmethod
    def approve_ticket(self, ticket_id: str, approver_id: str, 
                       comments: str = None) -> Ticket:
        """Approve a ticket."""
        pass
  
    @abstractmethod
    def deny_ticket(self, ticket_id: str, approver_id: str, reason: str) -> Ticket:
        """Deny a ticket."""
        pass
  
    @abstractmethod
    def add_comment(self, ticket_id: str, author_id: str, comment: str) -> Dict:
        """Add comment to ticket."""
        pass
  
    @abstractmethod
    def get_ticket_history(self, ticket_id: str) -> List[Dict]:
        """Get audit trail for ticket."""
        pass


class IDocumentStore(ABC):
    """Interface for documentation systems (Confluence, Notion, etc.)."""
  
    @abstractmethod
    def create_document(self, title: str, content: str, 
                        metadata: Dict = None) -> Dict:
        """Create a new document."""
        pass
  
    @abstractmethod
    def get_document(self, doc_id: str) -> Optional[Dict]:
        """Get document by ID."""
        pass
  
    @abstractmethod
    def update_document(self, doc_id: str, content: str, 
                        metadata: Dict = None) -> Dict:
        """Update document content."""
        pass
  
    @abstractmethod
    def delete_document(self, doc_id: str) -> bool:
        """Delete a document."""
        pass
  
    @abstractmethod
    def search_documents(self, query: str) -> List[Dict]:
        """Search documents by text."""
        pass
  
    @abstractmethod
    def list_documents(self, parent_id: str = None) -> List[Dict]:
        """List all documents."""
        pass
```

### 7.3 Factory Pattern

```python
# adapters/factory.py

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
```

---

## 8. RAG System

### 8.1 Overview

RAG (Retrieval Augmented Generation) grounds the LLM in organizational data, preventing hallucination.

```
┌─────────────────────────────────────────────────────────────────────────┐
│                         RAG PIPELINE                                    │
└─────────────────────────────────────────────────────────────────────────┘

                    INDEXING (One-time / Periodic)
                    ─────────────────────────────

┌──────────────┐    ┌──────────────┐    ┌──────────────┐    ┌────────────┐
│  IAM Data    │    │   Chunking   │    │  Embedding   │    │  ChromaDB  │
│              │───▶│              │───▶│    Model     │───▶│            │
│ • Entitle-   │    │ Split into   │    │              │    │ Store      │
│   ments      │    │ ~500 token   │    │ nomic-embed  │    │ vectors +  │
│ • Decisions  │    │ chunks       │    │ -text        │    │ metadata   │
│ • Policies   │    │              │    │              │    │            │
│ • Roles      │    │              │    │              │    │            │
└──────────────┘    └──────────────┘    └──────────────┘    └────────────┘


                    QUERY (Every request)
                    ─────────────────────

┌──────────────┐    ┌──────────────┐    ┌──────────────┐
│ User Query   │    │   Embed      │    │   Search     │
│              │───▶│   Query      │───▶│  ChromaDB    │
│ "What access │    │              │    │              │
│  for Data    │    │ Same model   │    │ Find top 5   │
│  Engineer?"  │    │              │    │ similar      │
└──────────────┘    └──────────────┘    └──────┬───────┘
                                               │
                                               ▼
┌──────────────────────────────────────────────────────────────────────┐
│                     AUGMENTED PROMPT                                  │
│                                                                       │
│  System: You are an IAM assistant. Use ONLY the following context.   │
│                                                                       │
│  Context:                                                             │
│  [Chunk 1: Data Engineer role template - birthright access...]       │
│  [Chunk 2: Historical decision IAM-2024-156 - approved BigQuery...]  │
│  [Chunk 3: Policy POL-003 - production access requires approval...]  │
│                                                                       │
│  User: What access should a new Data Engineer get?                   │
└──────────────────────────────────────────────────────────────────────┘
                                               │
                                               ▼
                                        ┌──────────────┐
                                        │     LLM      │
                                        │   (Ollama)   │
                                        │              │
                                        │  Grounded    │
                                        │  Response    │
                                        └──────────────┘
```

### 8.2 Collections

| Collection       | What It Stores       | Used For                                    |
| ---------------- | -------------------- | ------------------------------------------- |
| `entitlements` | Entitlement catalog  | "What is BigQuery Admin access?"            |
| `roles`        | Role templates       | "What should a Data Engineer have?"         |
| `policies`     | IAM policies         | "Can a contractor have prod access?"        |
| `decisions`    | Historical decisions | "Was this type of request approved before?" |

### 8.3 Implementation

```python
# rag/knowledge_base.py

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
```

---

## 9. Multi-Agent System

### 9.1 Agent Architecture

```
┌─────────────────────────────────────────────────────────────────────────┐
│                        ORCHESTRATOR AGENT                               │
│                                                                         │
│  Role: Route requests to specialized agents, maintain conversation     │
│                                                                         │
│  Capabilities:                                                          │
│  • Intent classification (onboard, access query, review, etc.)         │
│  • Entity extraction (user names, roles, entitlements)                 │
│  • Conversation memory                                                  │
│  • Response aggregation                                                 │
└─────────────────────────────────────────────────────────────────────────┘
         │                    │                    │
         ▼                    ▼                    ▼
┌─────────────────┐  ┌─────────────────┐  ┌─────────────────┐
│ LIFECYCLE AGENT │  │  ACCESS AGENT   │  │ TICKETING AGENT │
├─────────────────┤  ├─────────────────┤  ├─────────────────┤
│                 │  │                 │  │                 │
│ Tools:          │  │ Tools:          │  │ Tools:          │
│ • create_user   │  │ • get_role_     │  │ • create_ticket │
│ • update_user   │  │   template      │  │ • update_ticket │
│ • deactivate_   │  │ • get_peer_     │  │ • approve_ticket│
│   user          │  │   access        │  │ • deny_ticket   │
│ • get_user      │  │ • check_policy  │  │ • search_tickets│
│                 │  │ • recommend_    │  │                 │
│                 │  │   access        │  │                 │
└─────────────────┘  └─────────────────┘  └─────────────────┘
         │                    │                    │
         └────────────────────┴────────────────────┘
                              │
                              ▼
                  ┌─────────────────────┐
                  │ DOCUMENTATION AGENT │
                  ├─────────────────────┤
                  │                     │
                  │ Tools:              │
                  │ • create_audit_doc  │
                  │ • generate_report   │
                  │ • log_action        │
                  │                     │
                  └─────────────────────┘
```

### 9.2 Base Agent Implementation

```python
# agents/base_agent.py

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
```

### 9.3 Orchestrator Agent

```python
# agents/orchestrator.py

from typing import Dict, List, Optional, Tuple

from agents.base_agent import BaseAgent
from agents.lifecycle_agent import LifecycleAgent
from agents.access_agent import AccessAgent
from agents.ticketing_agent import TicketingAgent
from agents.documentation_agent import DocumentationAgent
from adapters.interfaces import IIdentityStore, ITicketSystem, IDocumentStore
from rag.knowledge_base import IAMKnowledgeBase


class OrchestratorAgent(BaseAgent):
    """Main agent that routes requests to specialized agents."""
  
    def __init__(
        self,
        identity_store: IIdentityStore,
        ticket_store: ITicketSystem,
        document_store: IDocumentStore,
        knowledge_base: IAMKnowledgeBase,
        llm_model: str = "llama3.1"
    ):
        self.identity_store = identity_store
        self.ticket_store = ticket_store
        self.document_store = document_store
      
        # Initialize sub-agents
        self.lifecycle_agent = LifecycleAgent(identity_store, knowledge_base, llm_model)
        self.access_agent = AccessAgent(identity_store, knowledge_base, llm_model)
        self.ticketing_agent = TicketingAgent(ticket_store, knowledge_base, llm_model)
        self.documentation_agent = DocumentationAgent(document_store, knowledge_base, llm_model)
      
        # Conversation memory
        self.conversations: Dict[str, List[Dict]] = {}
      
        super().__init__(
            name="Orchestrator",
            description="Routes IAM requests to specialized agents",
            llm_model=llm_model,
            knowledge_base=knowledge_base
        )
  
    def _register_tools(self) -> List[Dict]:
        return []  # Orchestrator doesn't have direct tools
  
    def _get_system_prompt(self) -> str:
        return """You are an IAM (Identity & Access Management) orchestrator.

Your job is to:
1. Understand the user's request
2. Classify the intent (onboarding, access query, access review, ticket management, etc.)
3. Extract relevant entities (user names, roles, departments, entitlements)
4. Route to the appropriate specialist agent
5. Aggregate and present the response

Intent categories:
- ONBOARDING: New employee setup
- OFFBOARDING: Employee leaving
- MOVER: Employee changing roles/departments
- ACCESS_QUERY: Questions about what access someone has or should have
- ACCESS_REQUEST: Requesting new access
- ACCESS_REVIEW: Reviewing/certifying existing access
- TICKET_QUERY: Questions about tickets
- POLICY_QUERY: Questions about IAM policies
- REPORT: Generate reports or documentation

Always be helpful, accurate, and cite sources from the knowledge base."""
  
    def _classify_intent(self, message: str) -> str:
        """Classify the intent of a message."""
        prompt = f"""Classify this IAM request into one of these categories:
ONBOARDING, OFFBOARDING, MOVER, ACCESS_QUERY, ACCESS_REQUEST, 
ACCESS_REVIEW, TICKET_QUERY, POLICY_QUERY, REPORT

Request: {message}

Respond with just the category name."""
      
        response = self._call_llm([
            {"role": "user", "content": prompt}
        ], use_tools=False)
      
        return response.strip().upper()
  
    def _extract_entities(self, message: str) -> Dict:
        """Extract entities from a message."""
        prompt = f"""Extract entities from this IAM request.

Request: {message}

Return a JSON object with these fields (use null if not found):
- user_name: string
- user_email: string
- department: string
- role: string
- manager_name: string
- entitlements: list of strings
- ticket_id: string

JSON:"""
      
        response = self._call_llm([
            {"role": "user", "content": prompt}
        ], use_tools=False)
      
        # Parse JSON (with error handling)
        import json
        try:
            return json.loads(response)
        except:
            return {}
  
    def chat(
        self, 
        message: str, 
        conversation_id: str = None
    ) -> Tuple[str, List[Dict]]:
        """Process a chat message and return response with sources."""
      
        # Classify intent
        intent = self._classify_intent(message)
      
        # Extract entities
        entities = self._extract_entities(message)
      
        # Route to appropriate agent
        if intent in ["ONBOARDING", "OFFBOARDING", "MOVER"]:
            result = self.lifecycle_agent.process(message, {"entities": entities})
        elif intent in ["ACCESS_QUERY", "ACCESS_REQUEST", "ACCESS_REVIEW"]:
            result = self.access_agent.process(message, {"entities": entities})
        elif intent == "TICKET_QUERY":
            result = self.ticketing_agent.process(message, {"entities": entities})
        elif intent == "POLICY_QUERY":
            result = self.access_agent.process(message, {"entities": entities})
        elif intent == "REPORT":
            result = self.documentation_agent.process(message, {"entities": entities})
        else:
            # Default: use RAG search and general response
            result = self.process(message)
      
        # Log for audit
        self.documentation_agent.log_interaction(message, result, intent, entities)
      
        return result["response"], result.get("sources", [])
  
    def onboard_user(
        self,
        name: str,
        email: str,
        department: str,
        role: str,
        manager_id: str = None
    ) -> Dict:
        """Onboard a new user (programmatic access)."""
        return self.lifecycle_agent.onboard(
            name=name,
            email=email,
            department=department,
            role=role,
            manager_id=manager_id
        )
  
    def review_access(self, user_id: str) -> Dict:
        """Review a user's access (programmatic access)."""
        return self.access_agent.review_user_access(user_id)
  
    def offboard_user(self, user_id: str) -> Dict:
        """Offboard a user (programmatic access)."""
        return self.lifecycle_agent.offboard(user_id)
```

---

## 10. API Specification

### 10.1 Endpoints Summary

| Method    | Endpoint                           | Description             |
| --------- | ---------------------------------- | ----------------------- |
| `GET`   | `/`                              | Health check            |
| `GET`   | `/health`                        | Detailed health status  |
| `POST`  | `/agent/chat`                    | Chat with AI agent      |
| `POST`  | `/agent/onboard`                 | Onboard new user        |
| `POST`  | `/agent/access-review/{user_id}` | Review user access      |
| `POST`  | `/agent/offboard/{user_id}`      | Offboard user           |
| `GET`   | `/users`                         | List users              |
| `POST`  | `/users`                         | Create user             |
| `GET`   | `/users/{id}`                    | Get user details        |
| `PATCH` | `/users/{id}`                    | Update user             |
| `GET`   | `/users/{id}/entitlements`       | Get user's entitlements |
| `GET`   | `/entitlements`                  | List entitlements       |
| `GET`   | `/entitlements/{id}`             | Get entitlement details |
| `GET`   | `/tickets`                       | List tickets            |
| `POST`  | `/tickets`                       | Create ticket           |
| `GET`   | `/tickets/{id}`                  | Get ticket details      |
| `PATCH` | `/tickets/{id}`                  | Update ticket           |
| `POST`  | `/tickets/{id}/approve`          | Approve ticket          |
| `POST`  | `/tickets/{id}/deny`             | Deny ticket             |
| `GET`   | `/tickets/{id}/history`          | Get ticket audit trail  |
| `POST`  | `/rag/search`                    | Search knowledge base   |
| `POST`  | `/rag/index`                     | Index new document      |

### 10.2 Key Request/Response Models

#### Chat Request

```json
POST /agent/chat
{
  "message": "What access should a new Data Engineer get?",
  "conversation_id": "conv_abc123"
}
```

#### Chat Response

```json
{
  "response": "Based on our role templates, a new Data Engineer should receive...",
  "conversation_id": "conv_abc123",
  "sources": [
    {
      "collection": "roles",
      "content": "Role: Data Engineer...",
      "metadata": {"role_name": "Data Engineer"}
    }
  ]
}
```

#### Onboard Request

```json
POST /agent/onboard
{
  "name": "John Smith",
  "email": "john.smith@company.com",
  "department": "Data & Analytics",
  "role": "Data Engineer",
  "manager_id": "usr_0050",
  "start_date": "2025-02-01"
}
```

#### Onboard Response

```json
{
  "user_id": "usr_0051",
  "message": "Successfully onboarded John Smith",
  "recommended_access": [
    {
      "entitlement_id": "ENT-001",
      "entitlement_name": "BigQuery Data Viewer",
      "risk_level": "low",
      "recommendation": "grant",
      "reason": "Birthright access for Data Engineer role"
    },
    {
      "entitlement_id": "ENT-003",
      "entitlement_name": "Production Database Admin",
      "risk_level": "critical",
      "recommendation": "deny",
      "reason": "Not part of standard Data Engineer access"
    }
  ],
  "tickets_created": ["IAM-2025-00042", "IAM-2025-00043"]
}
```

---

## 11. Implementation Phases (MVPs)

### 11.1 Phase Overview

```
┌─────────────────────────────────────────────────────────────────────────┐
│                      IMPLEMENTATION TIMELINE                            │
└─────────────────────────────────────────────────────────────────────────┘

Week 1-2         Week 3-4         Week 5-6         Week 7-8         Week 9-10
────────         ────────         ────────         ────────         ─────────
   │                │                │                │                │
   ▼                ▼                ▼                ▼                ▼
┌───────┐       ┌───────┐       ┌───────┐       ┌───────┐       ┌───────┐
│ MVP 0 │──────▶│ MVP 1 │──────▶│ MVP 2 │──────▶│ MVP 3 │──────▶│ MVP 4 │
│       │       │       │       │       │       │       │       │       │
│Found- │       │Life-  │       │Access │       │RAG +  │       │Full   │
│ation  │       │cycle  │       │Control│       │Ticket │       │Demo   │
└───────┘       └───────┘       └───────┘       └───────┘       └───────┘
```

### 11.2 MVP Details

#### MVP 0: Foundation (Week 1-2)

**Goal:** Project structure, basic infrastructure

| Deliverable               | Owner     | Status |
| ------------------------- | --------- | ------ |
| Project folder structure  | Saptarshi | ☐     |
| Data models (dataclasses) | Student   | ☐     |
| Adapter interfaces        | Saptarshi | ☐     |
| SQLite Identity Store     | Student   | ☐     |
| Seed data generator       | Student   | ☐     |
| Basic FastAPI setup       | Saptarshi | ☐     |
| Ollama + model setup      | Saptarshi | ☐     |

**Demo:** Create and retrieve users via API

---

#### MVP 1: Identity Lifecycle (Week 3-4)

**Goal:** JML operations working

| Deliverable                 | Owner     | Status |
| --------------------------- | --------- | ------ |
| SQLite Ticket Store         | Student   | ☐     |
| Lifecycle Agent             | Saptarshi | ☐     |
| Onboard flow (create user)  | Both      | ☐     |
| Offboard flow (deactivate)  | Both      | ☐     |
| API endpoints for lifecycle | Student   | ☐     |

**Demo:** "Onboard John as Data Engineer" → User created with birthright access

---

#### MVP 2: Access Control (Week 5-6)

**Goal:** AI-driven access recommendations

| Deliverable              | Owner     | Status |
| ------------------------ | --------- | ------ |
| ChromaDB + RAG setup     | Student   | ☐     |
| Index entitlements/roles | Student   | ☐     |
| Access Agent             | Saptarshi | ☐     |
| Peer comparison          | Both      | ☐     |
| Risk scoring             | Saptarshi | ☐     |

**Demo:** "What access should a Sales Rep have?" → AI recommendation with sources

---

#### MVP 3: RAG + Ticketing (Week 7-8)

**Goal:** Historical decisions inform AI, ticket workflow complete

| Deliverable                | Owner     | Status |
| -------------------------- | --------- | ------ |
| Index historical decisions | Student   | ☐     |
| Ticketing Agent            | Saptarshi | ☐     |
| Approval workflow          | Both      | ☐     |
| Ticket API endpoints       | Student   | ☐     |
| Documentation Agent        | Saptarshi | ☐     |

**Demo:** Full onboarding → tickets created → approval → access granted → audit trail

---

#### MVP 4: Full Demo (Week 9-10)

**Goal:** Investor-ready demonstration

| Deliverable        | Owner     | Status |
| ------------------ | --------- | ------ |
| Orchestrator Agent | Saptarshi | ☐     |
| CLI chat interface | Student   | ☐     |
| Demo script        | Both      | ☐     |
| Documentation      | Both      | ☐     |
| Polish & bug fixes | Both      | ☐     |

**Demo:** Complete investor presentation with live interaction

---

## 12. Setup & Installation

### 12.1 Prerequisites

```bash
# Required software
- Python 3.11+
- Ollama (https://ollama.ai)
- Git
```

### 12.2 Installation Steps

```bash
# 1. Clone the repository
git clone https://github.com/your-org/private-ai-iam.git
cd private-ai-iam

# 2. Create virtual environment
python -m venv venv
source venv/bin/activate  # Linux/Mac
# or
.\venv\Scripts\activate  # Windows

# 3. Install dependencies
pip install -r requirements.txt

# 4. Install Ollama models
ollama pull llama3.1
ollama pull nomic-embed-text

# 5. Create environment file
cp .env.example .env
# Edit .env with your settings

# 6. Initialize database with seed data
python scripts/seed_data.py

# 7. Index knowledge base
python scripts/index_knowledge_base.py

# 8. Run the server
python main.py serve --reload
```

### 12.3 Environment Variables

```bash
# .env.example

# Application
APP_NAME=Private AI for IAM
DEBUG=true

# Ollama / LLM
OLLAMA_BASE_URL=http://localhost:11434
LLM_MODEL=llama3.1
EMBEDDING_MODEL=nomic-embed-text

# Database
DATABASE_PATH=./data/iam.db

# RAG
CHROMA_PERSIST_DIR=./data/chroma

# Adapter types (simulator for development)
IDENTITY_STORE_TYPE=simulator
TICKET_STORE_TYPE=simulator
DOCUMENT_STORE_TYPE=simulator

# Future: Real integrations
# OKTA_DOMAIN=your-domain.okta.com
# OKTA_API_TOKEN=your-token
# SERVICENOW_INSTANCE=your-instance.service-now.com
```

### 12.4 Verify Installation

```bash
# Check Ollama is running
curl http://localhost:11434/api/tags

# Check API is running
curl http://localhost:8000/health

# Test chat endpoint
curl -X POST http://localhost:8000/agent/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "What access should a Data Engineer have?"}'
```

---

## 13. Task Assignments

### 13.1 Student Tasks Overview

| Task | Description             | Estimated Hours | Dependencies |
| ---- | ----------------------- | --------------- | ------------ |
| T1   | Data Models             | 3-4 hrs         | None         |
| T2   | Seed Data Generator     | 4-6 hrs         | T1           |
| T3   | SQLite Identity Store   | 6-8 hrs         | T1           |
| T4   | SQLite Ticket Store     | 6-8 hrs         | T1           |
| T5   | RAG Knowledge Base      | 8-10 hrs        | T2           |
| T6   | API Endpoints (Users)   | 4-6 hrs         | T3           |
| T7   | API Endpoints (Tickets) | 4-6 hrs         | T4           |
| T8   | CLI Chat Interface      | 4-6 hrs         | All above    |

### 13.2 Task Tracking Template

```markdown
# Task: [Task Name]
## Student: [Name]
## Started: [Date]

### Requirements
- [ ] Requirement 1
- [ ] Requirement 2
- [ ] Requirement 3

### Progress Log
| Date | Hours | What I Did | Blockers |
|------|-------|------------|----------|
|      |       |            |          |

### Questions for Mentor
1. 
2. 

### Review Feedback
- 
```

---

## 14. Testing Strategy

### 14.1 Test Categories

| Category    | What to Test                      | Tools           |
| ----------- | --------------------------------- | --------------- |
| Unit        | Individual functions, dataclasses | pytest          |
| Integration | Adapters, database operations     | pytest, SQLite  |
| API         | Endpoints, request/response       | pytest, httpx   |
| Agent       | LLM responses, tool usage         | Manual + pytest |
| E2E         | Full workflows                    | Manual scripts  |

### 14.2 Example Tests

```python
# tests/test_identity_store.py

import pytest
from adapters.simulators.sqlite_identity_store import SQLiteIdentityStore
from models.iam_models import User, UserStatus


@pytest.fixture
def store():
    """Create an in-memory store for testing."""
    return SQLiteIdentityStore(":memory:")


@pytest.fixture
def sample_user():
    return User(
        id="usr_test_001",
        email="test@company.com",
        name="Test User",
        department="Engineering",
        role="Software Engineer",
        status=UserStatus.ACTIVE,
        manager_id=None
    )


def test_create_user(store, sample_user):
    created = store.create_user(sample_user)
    assert created.id == sample_user.id
    assert created.email == sample_user.email


def test_get_user(store, sample_user):
    store.create_user(sample_user)
    retrieved = store.get_user(sample_user.id)
    assert retrieved is not None
    assert retrieved.name == sample_user.name


def test_get_nonexistent_user(store):
    retrieved = store.get_user("nonexistent")
    assert retrieved is None


def test_search_users(store, sample_user):
    store.create_user(sample_user)
    results = store.search_users({"department": "Engineering"})
    assert len(results) == 1
    assert results[0].id == sample_user.id


def test_get_peers(store):
    # Create multiple users in same department/role
    for i in range(3):
        store.create_user(User(
            id=f"usr_peer_{i}",
            email=f"peer{i}@company.com",
            name=f"Peer {i}",
            department="Engineering",
            role="Software Engineer",
            status=UserStatus.ACTIVE
        ))
  
    peers = store.get_peers("usr_peer_0")
    assert len(peers) == 2  # Excludes the user themselves
```

### 14.3 Running Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=. --cov-report=html

# Run specific test file
pytest tests/test_identity_store.py

# Run with verbose output
pytest -v
```

---

## 15. Future Roadmap

### 15.1 Post-MVP Enhancements

| Phase          | Feature           | Description                              |
| -------------- | ----------------- | ---------------------------------------- |
| **v1.1** | Real Integrations | Okta, ServiceNow, Confluence connectors  |
| **v1.2** | Web UI            | React dashboard for visualization        |
| **v1.3** | Scheduled Jobs    | Automated access reviews, certifications |
| **v2.0** | Multi-tenant      | Support multiple organizations           |
| **v2.1** | Fine-tuning       | Custom LLM training on org data          |
| **v2.2** | Workflow Engine   | Complex approval workflows               |

### 15.2 Integration Roadmap

```
┌─────────────────────────────────────────────────────────────────────────┐
│                      INTEGRATION PRIORITY                               │
└─────────────────────────────────────────────────────────────────────────┘

HIGH PRIORITY (First customers)
├── Identity: Okta, Azure AD, Google Workspace
├── Ticketing: ServiceNow, Jira
└── Docs: Confluence, SharePoint

MEDIUM PRIORITY (Expansion)
├── Identity: ForgeRock, Ping, OneLogin
├── Ticketing: Zendesk, Freshservice
└── Docs: Notion, Google Docs

LOW PRIORITY (Enterprise)
├── SIEM: Splunk, Datadog
├── GRC: Archer, ServiceNow GRC
└── Cloud: AWS IAM, GCP IAM, Azure RBAC
```

### 15.3 Commercialization Path

```
Phase 1: Open Source Core
├── Free: Simulators, basic agents, RAG
├── Community: GitHub, Discord support
└── Goal: Build user base, get feedback

Phase 2: Enterprise Add-ons
├── Paid: Real integrations, advanced workflows
├── Support: SLA-backed support
└── Goal: Revenue from enterprises

Phase 3: Managed Service
├── SaaS: Hosted version
├── Features: Multi-tenant, managed LLM
└── Goal: Recurring revenue
```

---

## 16. Appendix

### 16.1 Glossary

| Term                        | Definition                                          |
| --------------------------- | --------------------------------------------------- |
| **IAM**               | Identity and Access Management                      |
| **IGA**               | Identity Governance and Administration              |
| **JML**               | Joiner/Mover/Leaver (employee lifecycle)            |
| **Entitlement**       | A specific permission or access right               |
| **Birthright Access** | Access automatically granted based on role          |
| **SoD**               | Separation of Duties (conflicting permissions)      |
| **RAG**               | Retrieval Augmented Generation                      |
| **Embedding**         | Vector representation of text for similarity search |

### 16.2 References

* [Ollama Documentation](https://ollama.ai/docs)
* [ChromaDB Documentation](https://docs.trychroma.com/)
* [FastAPI Documentation](https://fastapi.tiangolo.com/)
* [Google ADK](https://google.github.io/adk-docs/)
* [LangChain Documentation](https://python.langchain.com/)

### 16.3 Contact

**Project Lead:** Saptarshi Paul

**Email:** [your-email]

**GitHub:** [repo-url]

---

*Document Version: 1.0*

*Last Updated: January 2025*
