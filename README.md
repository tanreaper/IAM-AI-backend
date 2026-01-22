# Private AI for IAM

**AI-powered Identity & Access Management orchestration with complete data privacy**

## Overview

Private AI for IAM is an intelligent orchestration layer that unifies identity lifecycle management, access control, ticketing, and documentation using locally-hosted LLMs. It provides natural language interaction while keeping all data processing on-premise.

## Key Features

- 🤖 **AI-Powered**: Natural language interface for IAM operations
- 🔒 **Privacy-First**: All AI processing happens locally using Ollama
- 🔌 **Pluggable Architecture**: Works with existing IAM tools (Okta, Azure AD, ServiceNow)
- 📚 **RAG System**: Learns from historical decisions and policies
- 🎯 **Multi-Agent**: Specialized agents for different IAM tasks
- 📊 **Automated Compliance**: Self-documenting audit trails

## Quick Start

### Prerequisites

- Python 3.11+
- [Ollama](https://ollama.ai) installed and running
- 16GB RAM minimum (for LLM inference)

### Installation

1. Clone the repository:
```bash
git clone https://github.com/your-org/private-ai-iam.git
cd private-ai-iam
```

2. Create virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: .\venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Install Ollama models:
```bash
ollama pull llama3.1
ollama pull nomic-embed-text
```

5. Setup environment:
```bash
cp .env.example .env
# Edit .env with your configuration
```

6. Run initial setup:
```bash
python main.py setup
```

### Running the Application

Start the API server:
```bash
python main.py serve
```

The API will be available at `http://localhost:8000`

API documentation: `http://localhost:8000/docs`

### Demo

Run the investor demo:
```bash
python main.py demo
```

## Usage Examples

### Chat Interface
```python
curl -X POST http://localhost:8000/agent/chat \
  -H "Content-Type: application/json" \
  -d '{
    "message": "What access should a new Data Engineer get?"
  }'
```

### Onboard User
```python
curl -X POST http://localhost:8000/agent/onboard \
  -H "Content-Type: application/json" \
  -d '{
    "name": "John Smith",
    "email": "john.smith@company.com",
    "department": "Data & Analytics",
    "role": "Data Engineer"
  }'
```

## Project Structure

```
private-ai-iam/
├── api/                # FastAPI REST API
├── agents/             # Multi-agent system
├── adapters/           # Pluggable integrations
├── rag/                # RAG knowledge base
├── models/             # Data models
├── scripts/            # Utility scripts
├── tests/              # Test suite
└── main.py             # Entry point
```

## Development

### Running Tests
```bash
pytest
```

### Code Formatting
```bash
black .
isort .
```

### Type Checking
```bash
mypy .
```

## Architecture

The system uses a multi-agent architecture with specialized agents:

- **Orchestrator Agent**: Routes requests to appropriate specialists
- **Lifecycle Agent**: Handles JML (Joiner/Mover/Leaver) operations
- **Access Agent**: Manages entitlements and recommendations
- **Ticketing Agent**: Creates and manages access request tickets
- **Documentation Agent**: Generates audit trails and reports

## Roadmap

- [x] MVP: Simulator-based development
- [x] RAG system with ChromaDB
- [x] Multi-agent orchestration
- [ ] Real integrations (Okta, ServiceNow)
- [ ] Web UI dashboard
- [ ] Advanced workflow engine
- [ ] Multi-tenant support

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for contribution guidelines.

## License

[MIT License](LICENSE)

## Support

For issues and questions, please use [GitHub Issues](https://github.com/your-org/private-ai-iam/issues).

---

**Built with ❤️ for the enterprise IAM community**