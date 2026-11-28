from datetime import datetime, timezone
from typing import Optional

from app.core.database import supabase

TABLE = "works"


def list_works(user_id: str, status: Optional[str] = None) -> list[dict]:
    query = supabase.table(TABLE).select("*").eq("user_id", user_id)
    if status:
        query = query.eq("status", status)
    return query.order("updated_at", desc=True).execute().data


def get_work(user_id: str, work_id: str) -> Optional[dict]:
    rows = (
        supabase.table(TABLE).select("*").eq("user_id", user_id).eq("id", work_id).execute().data
    )
    return rows[0] if rows else None


def get_by_ao3_id(user_id: str, ao3_work_id: int) -> Optional[dict]:
    rows = (
        supabase.table(TABLE)
        .select("*")
        .eq("user_id", user_id)
        .eq("ao3_work_id", ao3_work_id)
        .execute()
        .data
    )
    return rows[0] if rows else None


def create_work(user_id: str, data: dict) -> dict:
    return supabase.table(TABLE).insert({**data, "user_id": user_id}).execute().data[0]


def update_work(user_id: str, work_id: str, changes: dict) -> Optional[dict]:
    changes = {**changes, "updated_at": datetime.now(timezone.utc).isoformat()}
    rows = (
        supabase.table(TABLE)
        .update(changes)
        .eq("user_id", user_id)
        .eq("id", work_id)
        .execute()
        .data
    )
    return rows[0] if rows else None


def delete_work(user_id: str, work_id: str) -> bool:
    rows = (
        supabase.table(TABLE).delete().eq("user_id", user_id).eq("id", work_id).execute().data
    )
    return bool(rows)
