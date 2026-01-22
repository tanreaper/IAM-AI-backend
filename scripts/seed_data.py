"""Generate test data for development."""

import json
import random
from datetime import datetime, timedelta
from faker import Faker
from pathlib import Path

# Initialize Faker
fake = Faker()

# Ensure data directory exists
data_dir = Path("data")
data_dir.mkdir(exist_ok=True)


def generate_users(count=50):
    """Generate sample users."""
    users = []
    departments = ["Engineering", "Sales", "Marketing", "HR", "Finance", "Data & Analytics"]
    roles = {
        "Engineering": ["Software Engineer", "Senior Engineer", "Tech Lead", "Engineering Manager"],
        "Sales": ["Sales Rep", "Account Executive", "Sales Manager", "VP Sales"],
        "Marketing": ["Marketing Specialist", "Content Creator", "Marketing Manager", "CMO"],
        "HR": ["HR Specialist", "Recruiter", "HR Manager", "CHRO"],
        "Finance": ["Accountant", "Financial Analyst", "Controller", "CFO"],
        "Data & Analytics": ["Data Analyst", "Data Engineer", "Data Scientist", "Analytics Manager"]
    }

    for i in range(count):
        dept = random.choice(departments)
        role = random.choice(roles[dept])

        user = {
            "id": f"usr_{str(i+1).zfill(4)}",
            "email": fake.email(),
            "name": fake.name(),
            "department": dept,
            "role": role,
            "status": random.choice(["active", "active", "active", "inactive"]),  # More active users
            "manager_id": f"usr_{str(random.randint(1, 10)).zfill(4)}" if i > 10 else None,
            "hire_date": fake.date_between(start_date="-5y", end_date="today").isoformat(),
            "location": fake.city(),
            "employee_type": random.choice(["FTE", "FTE", "FTE", "Contractor"])  # More FTEs
        }
        users.append(user)

    return users


def generate_entitlements():
    """Generate sample entitlements."""
    entitlements = [
        # Low Risk - Basic Access
        {
            "id": "ENT-001",
            "name": "Email Access",
            "description": "Access to corporate email",
            "system": "Google Workspace",
            "risk_level": "low",
            "owner": "IT Admin",
            "typical_roles": ["All"],
            "requires_approval": False
        },
        {
            "id": "ENT-002",
            "name": "Slack Access",
            "description": "Access to Slack workspace",
            "system": "Slack",
            "risk_level": "low",
            "owner": "IT Admin",
            "typical_roles": ["All"],
            "requires_approval": False
        },
        {
            "id": "ENT-003",
            "name": "Jira User",
            "description": "Basic Jira access",
            "system": "Jira",
            "risk_level": "low",
            "owner": "Engineering Manager",
            "typical_roles": ["Engineering", "Product"],
            "requires_approval": False
        },

        # Medium Risk
        {
            "id": "ENT-010",
            "name": "GitHub Developer",
            "description": "Read/write access to code repositories",
            "system": "GitHub",
            "risk_level": "medium",
            "owner": "Engineering Manager",
            "typical_roles": ["Software Engineer", "Data Engineer"],
            "requires_approval": True
        },
        {
            "id": "ENT-011",
            "name": "AWS Console Read",
            "description": "Read-only AWS console access",
            "system": "AWS",
            "risk_level": "medium",
            "owner": "DevOps Lead",
            "typical_roles": ["Software Engineer", "DevOps"],
            "requires_approval": True
        },
        {
            "id": "ENT-012",
            "name": "Salesforce User",
            "description": "Basic Salesforce CRM access",
            "system": "Salesforce",
            "risk_level": "medium",
            "owner": "Sales Operations",
            "typical_roles": ["Sales", "Marketing"],
            "requires_approval": True
        },

        # High Risk
        {
            "id": "ENT-020",
            "name": "Production Database Read",
            "description": "Read access to production database",
            "system": "PostgreSQL",
            "risk_level": "high",
            "owner": "Data Team Lead",
            "typical_roles": ["Data Engineer", "Data Scientist"],
            "requires_approval": True,
            "auto_expire_days": 90
        },
        {
            "id": "ENT-021",
            "name": "AWS Admin",
            "description": "Full AWS administrative access",
            "system": "AWS",
            "risk_level": "critical",
            "owner": "CTO",
            "typical_roles": ["DevOps Lead", "Infrastructure Engineer"],
            "requires_approval": True,
            "auto_expire_days": 30
        },
        {
            "id": "ENT-022",
            "name": "Financial System Admin",
            "description": "Administrative access to financial systems",
            "system": "QuickBooks",
            "risk_level": "critical",
            "owner": "CFO",
            "typical_roles": ["Controller", "CFO"],
            "requires_approval": True,
            "sod_conflicts": ["ENT-023"]
        },
        {
            "id": "ENT-023",
            "name": "Payroll Admin",
            "description": "Access to payroll systems",
            "system": "ADP",
            "risk_level": "critical",
            "owner": "HR Manager",
            "typical_roles": ["HR Manager", "Payroll Specialist"],
            "requires_approval": True,
            "sod_conflicts": ["ENT-022"]
        }
    ]

    return entitlements


def generate_role_templates():
    """Generate role templates with standard access."""
    role_templates = [
        {
            "role_name": "Software Engineer",
            "department": "Engineering",
            "description": "Software development role",
            "birthright_entitlements": ["ENT-001", "ENT-002", "ENT-003", "ENT-010"],
            "requestable_entitlements": ["ENT-011", "ENT-020"],
            "prohibited_entitlements": ["ENT-022", "ENT-023"],
            "typical_manager_role": "Engineering Manager"
        },
        {
            "role_name": "Data Engineer",
            "department": "Data & Analytics",
            "description": "Data pipeline and infrastructure role",
            "birthright_entitlements": ["ENT-001", "ENT-002", "ENT-003", "ENT-010"],
            "requestable_entitlements": ["ENT-011", "ENT-020"],
            "prohibited_entitlements": ["ENT-022", "ENT-023"],
            "typical_manager_role": "Analytics Manager"
        },
        {
            "role_name": "Sales Rep",
            "department": "Sales",
            "description": "Sales representative role",
            "birthright_entitlements": ["ENT-001", "ENT-002", "ENT-012"],
            "requestable_entitlements": [],
            "prohibited_entitlements": ["ENT-010", "ENT-020", "ENT-021"],
            "typical_manager_role": "Sales Manager"
        },
        {
            "role_name": "HR Manager",
            "department": "HR",
            "description": "Human resources management role",
            "birthright_entitlements": ["ENT-001", "ENT-002"],
            "requestable_entitlements": ["ENT-023"],
            "prohibited_entitlements": ["ENT-022"],
            "typical_manager_role": "CHRO"
        },
        {
            "role_name": "Financial Analyst",
            "department": "Finance",
            "description": "Financial analysis and reporting role",
            "birthright_entitlements": ["ENT-001", "ENT-002"],
            "requestable_entitlements": ["ENT-022"],
            "prohibited_entitlements": ["ENT-023"],
            "typical_manager_role": "Controller"
        }
    ]

    return role_templates


def generate_access_decisions(count=100):
    """Generate historical access decisions for RAG training."""
    decisions = []

    for i in range(count):
        decision = {
            "id": f"DEC-{str(i+1).zfill(4)}",
            "ticket_id": f"IAM-2024-{str(i+1).zfill(4)}",
            "requestor_role": random.choice(["Software Engineer", "Data Engineer", "Sales Rep", "HR Specialist"]),
            "requestor_department": random.choice(["Engineering", "Sales", "HR", "Finance"]),
            "requested_entitlement_id": f"ENT-{str(random.randint(1, 23)).zfill(3)}",
            "requested_entitlement_name": random.choice(["GitHub Developer", "AWS Console Read", "Production Database Read"]),
            "outcome": random.choice(["approved", "approved", "approved", "denied"]),  # More approvals
            "reason": fake.sentence(),
            "decided_by": f"usr_{str(random.randint(1, 10)).zfill(4)}",
            "decided_at": fake.date_time_between(start_date="-1y", end_date="now").isoformat(),
            "risk_level": random.choice(["low", "medium", "high", "critical"]),
            "was_exception": random.choice([False, False, False, True])  # Fewer exceptions
        }
        decisions.append(decision)

    return decisions


def generate_policies():
    """Generate IAM policies."""
    policies = [
        {
            "id": "POL-001",
            "name": "Separation of Duties - Finance",
            "description": "Prevent single user from having both payment creation and approval access",
            "policy_type": "sod",
            "rule": "Users cannot have both ENT-022 (Financial System Admin) and ENT-023 (Payroll Admin)",
            "enforcement": "hard_block",
            "affected_roles": ["Controller", "CFO", "HR Manager"],
            "affected_entitlements": ["ENT-022", "ENT-023"],
            "compliance_frameworks": ["SOX", "SOC2"],
            "owner": "Compliance Officer"
        },
        {
            "id": "POL-002",
            "name": "Production Access Approval",
            "description": "All production access requires manager approval",
            "policy_type": "approval",
            "rule": "Entitlements with risk_level='high' or 'critical' require manager approval",
            "enforcement": "hard_block",
            "affected_entitlements": ["ENT-020", "ENT-021", "ENT-022", "ENT-023"],
            "compliance_frameworks": ["SOC2"],
            "owner": "Security Team"
        },
        {
            "id": "POL-003",
            "name": "Contractor Restrictions",
            "description": "Contractors cannot have administrative access",
            "policy_type": "restriction",
            "rule": "employee_type='Contractor' cannot have risk_level='critical' entitlements",
            "enforcement": "hard_block",
            "affected_roles": ["All Contractors"],
            "compliance_frameworks": ["Internal Policy"],
            "owner": "HR"
        },
        {
            "id": "POL-004",
            "name": "Privileged Access Expiry",
            "description": "High-risk access must expire and be recertified",
            "policy_type": "expiry",
            "rule": "Entitlements with risk_level='critical' expire after 30 days",
            "enforcement": "warning",
            "affected_entitlements": ["ENT-021", "ENT-022", "ENT-023"],
            "compliance_frameworks": ["ISO27001"],
            "owner": "Security Team"
        }
    ]

    return policies


def main():
    """Generate all seed data."""
    print("Generating seed data...")

    # Generate data
    users = generate_users(50)
    entitlements = generate_entitlements()
    role_templates = generate_role_templates()
    decisions = generate_access_decisions(100)
    policies = generate_policies()

    # Save to JSON files
    with open(data_dir / "users.json", "w") as f:
        json.dump(users, f, indent=2)
    print(f"✓ Generated {len(users)} users")

    with open(data_dir / "entitlements.json", "w") as f:
        json.dump(entitlements, f, indent=2)
    print(f"✓ Generated {len(entitlements)} entitlements")

    with open(data_dir / "role_templates.json", "w") as f:
        json.dump(role_templates, f, indent=2)
    print(f"✓ Generated {len(role_templates)} role templates")

    with open(data_dir / "decisions.json", "w") as f:
        json.dump(decisions, f, indent=2)
    print(f"✓ Generated {len(decisions)} historical decisions")

    with open(data_dir / "policies.json", "w") as f:
        json.dump(policies, f, indent=2)
    print(f"✓ Generated {len(policies)} policies")

    print("\nSeed data generation complete!")
    print(f"Files created in: {data_dir.absolute()}")


if __name__ == "__main__":
    main()