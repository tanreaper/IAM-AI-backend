"""SQLite-based identity store simulator."""

import sqlite3
from typing import List, Optional, Dict
from datetime import datetime

from adapters.interfaces import IIdentityStore
from models.iam_models import User, Entitlement, UserEntitlement, UserStatus


class SQLiteIdentityStore(IIdentityStore):
    """SQLite implementation of identity store for development."""

    def __init__(self, db_path: str):
        self.db_path = db_path
        self._init_database()

    def _init_database(self):
        """Initialize database tables."""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()

            # Create users table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS users (
                    id TEXT PRIMARY KEY,
                    email TEXT UNIQUE NOT NULL,
                    name TEXT NOT NULL,
                    department TEXT,
                    role TEXT,
                    status TEXT,
                    manager_id TEXT,
                    hire_date TEXT,
                    termination_date TEXT,
                    location TEXT,
                    employee_type TEXT
                )
            """)

            # Create entitlements table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS entitlements (
                    id TEXT PRIMARY KEY,
                    name TEXT NOT NULL,
                    description TEXT,
                    system TEXT,
                    risk_level TEXT,
                    owner TEXT,
                    typical_roles TEXT,
                    requires_approval INTEGER,
                    auto_expire_days INTEGER,
                    sod_conflicts TEXT
                )
            """)

            # Create user_entitlements table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS user_entitlements (
                    user_id TEXT,
                    entitlement_id TEXT,
                    granted_at TEXT,
                    granted_by TEXT,
                    justification TEXT,
                    expires_at TEXT,
                    ticket_id TEXT,
                    PRIMARY KEY (user_id, entitlement_id),
                    FOREIGN KEY (user_id) REFERENCES users(id),
                    FOREIGN KEY (entitlement_id) REFERENCES entitlements(id)
                )
            """)

            conn.commit()

    def get_user(self, user_id: str) -> Optional[User]:
        """Get user by ID."""
        with sqlite3.connect(self.db_path) as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))
            row = cursor.fetchone()

            if row:
                return User(
                    id=row["id"],
                    email=row["email"],
                    name=row["name"],
                    department=row["department"],
                    role=row["role"],
                    status=UserStatus(row["status"]),
                    manager_id=row["manager_id"],
                    hire_date=row["hire_date"],
                    termination_date=row["termination_date"],
                    location=row["location"],
                    employee_type=row["employee_type"] or "FTE"
                )
        return None

    def get_user_by_email(self, email: str) -> Optional[User]:
        """Get user by email."""
        with sqlite3.connect(self.db_path) as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM users WHERE email = ?", (email,))
            row = cursor.fetchone()

            if row:
                return User(
                    id=row["id"],
                    email=row["email"],
                    name=row["name"],
                    department=row["department"],
                    role=row["role"],
                    status=UserStatus(row["status"]),
                    manager_id=row["manager_id"],
                    hire_date=row["hire_date"],
                    termination_date=row["termination_date"],
                    location=row["location"],
                    employee_type=row["employee_type"] or "FTE"
                )
        return None

    def create_user(self, user: User) -> User:
        """Create a new user."""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO users (id, email, name, department, role, status,
                                 manager_id, hire_date, termination_date,
                                 location, employee_type)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                user.id, user.email, user.name, user.department, user.role,
                user.status.value, user.manager_id, user.hire_date,
                user.termination_date, user.location, user.employee_type
            ))
            conn.commit()
        return user

    def update_user(self, user_id: str, updates: Dict) -> User:
        """Update user fields."""
        # Build update query
        fields = []
        values = []
        for key, value in updates.items():
            if key != "id":  # Don't update ID
                fields.append(f"{key} = ?")
                if isinstance(value, UserStatus):
                    values.append(value.value)
                else:
                    values.append(value)

        values.append(user_id)
        query = f"UPDATE users SET {', '.join(fields)} WHERE id = ?"

        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute(query, values)
            conn.commit()

        return self.get_user(user_id)

    def deactivate_user(self, user_id: str) -> User:
        """Deactivate (offboard) a user."""
        return self.update_user(user_id, {
            "status": UserStatus.INACTIVE,
            "termination_date": datetime.now().isoformat()
        })

    def search_users(self, query: Dict) -> List[User]:
        """Search users by criteria."""
        conditions = []
        values = []

        for key, value in query.items():
            conditions.append(f"{key} = ?")
            if isinstance(value, UserStatus):
                values.append(value.value)
            else:
                values.append(value)

        where_clause = " AND ".join(conditions) if conditions else "1=1"
        sql = f"SELECT * FROM users WHERE {where_clause}"

        with sqlite3.connect(self.db_path) as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            cursor.execute(sql, values)
            rows = cursor.fetchall()

            users = []
            for row in rows:
                users.append(User(
                    id=row["id"],
                    email=row["email"],
                    name=row["name"],
                    department=row["department"],
                    role=row["role"],
                    status=UserStatus(row["status"]),
                    manager_id=row["manager_id"],
                    hire_date=row["hire_date"],
                    termination_date=row["termination_date"],
                    location=row["location"],
                    employee_type=row["employee_type"] or "FTE"
                ))
            return users

    def get_user_entitlements(self, user_id: str) -> List[Entitlement]:
        """Get all entitlements for a user."""
        # TODO: Implement this method
        return []

    def get_peers(self, user_id: str) -> List[User]:
        """Get users in same department and role."""
        user = self.get_user(user_id)
        if not user:
            return []

        with sqlite3.connect(self.db_path) as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            cursor.execute("""
                SELECT * FROM users
                WHERE department = ? AND role = ? AND id != ?
            """, (user.department, user.role, user_id))
            rows = cursor.fetchall()

            peers = []
            for row in rows:
                peers.append(User(
                    id=row["id"],
                    email=row["email"],
                    name=row["name"],
                    department=row["department"],
                    role=row["role"],
                    status=UserStatus(row["status"]),
                    manager_id=row["manager_id"],
                    hire_date=row["hire_date"],
                    termination_date=row["termination_date"],
                    location=row["location"],
                    employee_type=row["employee_type"] or "FTE"
                ))
            return peers

    def assign_entitlement(self, user_id: str, entitlement_id: str,
                          granted_by: str, justification: str) -> UserEntitlement:
        """Assign an entitlement to a user."""
        ue = UserEntitlement(
            user_id=user_id,
            entitlement_id=entitlement_id,
            granted_at=datetime.now().isoformat(),
            granted_by=granted_by,
            justification=justification
        )

        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("""
                INSERT OR REPLACE INTO user_entitlements
                (user_id, entitlement_id, granted_at, granted_by, justification,
                 expires_at, ticket_id)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (
                ue.user_id, ue.entitlement_id, ue.granted_at, ue.granted_by,
                ue.justification, ue.expires_at, ue.ticket_id
            ))
            conn.commit()

        return ue

    def revoke_entitlement(self, user_id: str, entitlement_id: str) -> bool:
        """Revoke an entitlement from a user."""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("""
                DELETE FROM user_entitlements
                WHERE user_id = ? AND entitlement_id = ?
            """, (user_id, entitlement_id))
            conn.commit()
            return cursor.rowcount > 0