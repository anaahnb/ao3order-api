from supabase import Client, create_client

from app.core.config import get_settings

_settings = get_settings()

supabase: Client = create_client(_settings.supabase_url, _settings.supabase_secret_key)
