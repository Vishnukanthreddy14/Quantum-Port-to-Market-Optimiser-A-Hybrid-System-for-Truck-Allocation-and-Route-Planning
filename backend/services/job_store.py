import json
import os
import sqlite3
import uuid
from datetime import datetime, timezone
from typing import Dict, Any, List, Optional

DB_PATH = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "data", "jobs.db"))


def _get_conn() -> sqlite3.Connection:
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS optimization_jobs (
            job_id TEXT PRIMARY KEY,
            scenario_name TEXT NOT NULL,
            mode TEXT NOT NULL,
            status TEXT NOT NULL,
            created_at TEXT NOT NULL,
            classical_distance_km REAL,
            quantum_distance_km REAL,
            classical_cost_usd REAL,
            quantum_cost_usd REAL,
            payload_json TEXT NOT NULL
        )
        """
    )
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS users (
            id TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
        """
    )
    conn.commit()
    return conn


def save_job(
    scenario_name: str,
    mode: str,
    result_payload: Dict[str, Any],
    classical_distance_km: Optional[float] = None,
    quantum_distance_km: Optional[float] = None,
    classical_cost_usd: Optional[float] = None,
    quantum_cost_usd: Optional[float] = None,
) -> str:
    job_id = str(uuid.uuid4())[:8]
    created_at = datetime.now(timezone.utc).isoformat()
    conn = _get_conn()
    try:
        conn.execute(
            """
            INSERT INTO optimization_jobs (
                job_id, scenario_name, mode, status, created_at,
                classical_distance_km, quantum_distance_km,
                classical_cost_usd, quantum_cost_usd, payload_json
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                job_id,
                scenario_name,
                mode,
                "COMPLETED",
                created_at,
                classical_distance_km,
                quantum_distance_km,
                classical_cost_usd,
                quantum_cost_usd,
                json.dumps(result_payload),
            ),
        )
        conn.commit()
    finally:
        conn.close()
    return job_id


def list_jobs(limit: int = 20) -> List[Dict[str, Any]]:
    conn = _get_conn()
    try:
        rows = conn.execute(
            """
            SELECT job_id, scenario_name, mode, status, created_at,
                   classical_distance_km, quantum_distance_km,
                   classical_cost_usd, quantum_cost_usd
            FROM optimization_jobs
            ORDER BY created_at DESC
            LIMIT ?
            """,
            (limit,),
        ).fetchall()
        return [dict(r) for r in rows]
    finally:
        conn.close()


def get_job(job_id: str) -> Optional[Dict[str, Any]]:
    conn = _get_conn()
    try:
        row = conn.execute(
            "SELECT * FROM optimization_jobs WHERE job_id = ?", (job_id,)
        ).fetchone()
        if not row:
            return None
        d = dict(row)
        d["result"] = json.loads(d.pop("payload_json"))
        return d
    finally:
        conn.close()


def create_user(name: str, email: str, password_hash: str) -> Dict[str, Any]:
    conn = _get_conn()
    user_id = str(uuid.uuid4())[:8]
    created_at = datetime.now(timezone.utc).isoformat()
    try:
        conn.execute(
            "INSERT INTO users (id, name, email, password_hash, created_at) VALUES (?, ?, ?, ?, ?)",
            (user_id, name, email.lower().strip(), password_hash, created_at),
        )
        conn.commit()
        return {"id": user_id, "name": name, "email": email.lower().strip()}
    finally:
        conn.close()


def get_user_by_email(email: str) -> Optional[Dict[str, Any]]:
    conn = _get_conn()
    try:
        row = conn.execute(
            "SELECT id, name, email, password_hash, created_at FROM users WHERE email = ?",
            (email.lower().strip(),),
        ).fetchone()
        return dict(row) if row else None
    finally:
        conn.close()
