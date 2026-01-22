"""SQLite-based ticket store simulator."""

import sqlite3
import json
from typing import List, Optional, Dict
from datetime import datetime

from adapters.interfaces import ITicketSystem
from models.iam_models import Ticket, TicketStatus, TicketType


class SQLiteTicketStore(ITicketSystem):
    """SQLite implementation of ticket system for development."""

    def __init__(self, db_path: str):
        self.db_path = db_path
        self._init_database()

    def _init_database(self):
        """Initialize database tables."""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()

            # Create tickets table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS tickets (
                    id TEXT PRIMARY KEY,
                    type TEXT NOT NULL,
                    status TEXT NOT NULL,
                    title TEXT NOT NULL,
                    description TEXT,
                    requestor_id TEXT NOT NULL,
                    target_user_id TEXT NOT NULL,
                    entitlement_ids TEXT,
                    justification TEXT,
                    created_at TEXT NOT NULL,
                    updated_at TEXT NOT NULL,
                    resolved_at TEXT,
                    assigned_to TEXT,
                    approved_by TEXT,
                    denial_reason TEXT,
                    comments TEXT
                )
            """)

            # Create ticket_history table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS ticket_history (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    ticket_id TEXT NOT NULL,
                    action TEXT NOT NULL,
                    actor TEXT NOT NULL,
                    timestamp TEXT NOT NULL,
                    details TEXT,
                    FOREIGN KEY (ticket_id) REFERENCES tickets(id)
                )
            """)

            conn.commit()

    def create_ticket(self, ticket: Ticket) -> Ticket:
        """Create a new ticket."""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO tickets (id, type, status, title, description,
                                   requestor_id, target_user_id, entitlement_ids,
                                   justification, created_at, updated_at,
                                   resolved_at, assigned_to, approved_by,
                                   denial_reason, comments)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                ticket.id,
                ticket.type.value,
                ticket.status.value,
                ticket.title,
                ticket.description,
                ticket.requestor_id,
                ticket.target_user_id,
                json.dumps(ticket.entitlement_ids),
                ticket.justification,
                ticket.created_at,
                ticket.updated_at,
                ticket.resolved_at,
                ticket.assigned_to,
                ticket.approved_by,
                ticket.denial_reason,
                json.dumps(ticket.comments)
            ))

            # Add to history
            self._add_history(cursor, ticket.id, "CREATED", ticket.requestor_id,
                            {"status": ticket.status.value})

            conn.commit()
        return ticket

    def get_ticket(self, ticket_id: str) -> Optional[Ticket]:
        """Get ticket by ID."""
        with sqlite3.connect(self.db_path) as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM tickets WHERE id = ?", (ticket_id,))
            row = cursor.fetchone()

            if row:
                return self._row_to_ticket(row)
        return None

    def update_ticket(self, ticket_id: str, updates: Dict, updated_by: str) -> Ticket:
        """Update ticket fields."""
        # Build update query
        fields = []
        values = []
        for key, value in updates.items():
            if key != "id":  # Don't update ID
                fields.append(f"{key} = ?")
                if isinstance(value, (TicketStatus, TicketType)):
                    values.append(value.value)
                elif isinstance(value, (list, dict)):
                    values.append(json.dumps(value))
                else:
                    values.append(value)

        # Always update updated_at
        fields.append("updated_at = ?")
        values.append(datetime.now().isoformat())

        values.append(ticket_id)
        query = f"UPDATE tickets SET {', '.join(fields)} WHERE id = ?"

        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute(query, values)

            # Add to history
            self._add_history(cursor, ticket_id, "UPDATED", updated_by, updates)

            conn.commit()

        return self.get_ticket(ticket_id)

    def search_tickets(self, query: Dict) -> List[Ticket]:
        """Search tickets by criteria."""
        conditions = []
        values = []

        for key, value in query.items():
            conditions.append(f"{key} = ?")
            if isinstance(value, (TicketStatus, TicketType)):
                values.append(value.value)
            else:
                values.append(value)

        where_clause = " AND ".join(conditions) if conditions else "1=1"
        sql = f"SELECT * FROM tickets WHERE {where_clause}"

        with sqlite3.connect(self.db_path) as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            cursor.execute(sql, values)
            rows = cursor.fetchall()

            return [self._row_to_ticket(row) for row in rows]

    def get_pending_approvals(self, approver_id: str) -> List[Ticket]:
        """Get tickets pending approval by a user."""
        return self.search_tickets({
            "status": TicketStatus.PENDING_APPROVAL.value,
            "assigned_to": approver_id
        })

    def approve_ticket(self, ticket_id: str, approver_id: str,
                       comments: str = None) -> Ticket:
        """Approve a ticket."""
        ticket = self.get_ticket(ticket_id)
        if not ticket:
            raise ValueError(f"Ticket {ticket_id} not found")

        updates = {
            "status": TicketStatus.APPROVED,
            "approved_by": approver_id,
            "resolved_at": datetime.now().isoformat()
        }

        if comments:
            ticket.comments.append({
                "author": approver_id,
                "timestamp": datetime.now().isoformat(),
                "text": comments
            })
            updates["comments"] = ticket.comments

        return self.update_ticket(ticket_id, updates, approver_id)

    def deny_ticket(self, ticket_id: str, approver_id: str, reason: str) -> Ticket:
        """Deny a ticket."""
        ticket = self.get_ticket(ticket_id)
        if not ticket:
            raise ValueError(f"Ticket {ticket_id} not found")

        updates = {
            "status": TicketStatus.DENIED,
            "denial_reason": reason,
            "resolved_at": datetime.now().isoformat()
        }

        return self.update_ticket(ticket_id, updates, approver_id)

    def add_comment(self, ticket_id: str, author_id: str, comment: str) -> Dict:
        """Add comment to ticket."""
        ticket = self.get_ticket(ticket_id)
        if not ticket:
            raise ValueError(f"Ticket {ticket_id} not found")

        new_comment = {
            "author": author_id,
            "timestamp": datetime.now().isoformat(),
            "text": comment
        }

        ticket.comments.append(new_comment)

        self.update_ticket(ticket_id, {"comments": ticket.comments}, author_id)

        return new_comment

    def get_ticket_history(self, ticket_id: str) -> List[Dict]:
        """Get audit trail for ticket."""
        with sqlite3.connect(self.db_path) as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            cursor.execute("""
                SELECT * FROM ticket_history
                WHERE ticket_id = ?
                ORDER BY timestamp ASC
            """, (ticket_id,))
            rows = cursor.fetchall()

            history = []
            for row in rows:
                history.append({
                    "action": row["action"],
                    "actor": row["actor"],
                    "timestamp": row["timestamp"],
                    "details": json.loads(row["details"]) if row["details"] else {}
                })

            return history

    def _row_to_ticket(self, row) -> Ticket:
        """Convert database row to Ticket object."""
        return Ticket(
            id=row["id"],
            type=TicketType(row["type"]),
            status=TicketStatus(row["status"]),
            title=row["title"],
            description=row["description"],
            requestor_id=row["requestor_id"],
            target_user_id=row["target_user_id"],
            entitlement_ids=json.loads(row["entitlement_ids"]) if row["entitlement_ids"] else [],
            justification=row["justification"],
            created_at=row["created_at"],
            updated_at=row["updated_at"],
            resolved_at=row["resolved_at"],
            assigned_to=row["assigned_to"],
            approved_by=row["approved_by"],
            denial_reason=row["denial_reason"],
            comments=json.loads(row["comments"]) if row["comments"] else []
        )

    def _add_history(self, cursor, ticket_id: str, action: str, actor: str, details: Dict = None):
        """Add entry to ticket history."""
        cursor.execute("""
            INSERT INTO ticket_history (ticket_id, action, actor, timestamp, details)
            VALUES (?, ?, ?, ?, ?)
        """, (
            ticket_id,
            action,
            actor,
            datetime.now().isoformat(),
            json.dumps(details) if details else None
        ))