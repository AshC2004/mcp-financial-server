"""Supabase client initialization."""

from __future__ import annotations

from typing import TYPE_CHECKING

from src.config.env import get_settings

if TYPE_CHECKING:
    from supabase import Client

_client: Client | None = None


def get_supabase_client() -> Client:
    """Return a singleton Supabase client using the service role key."""
    global _client
    if _client is None:
        from supabase import create_client

        settings = get_settings()
        _client = create_client(
            settings.supabase_url,
            settings.supabase_service_role_key,
        )
    return _client


def __getattr__(name: str):
    if name == "supabase":
        return get_supabase_client()
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
