from supabase import create_client, Client
from ..core.config import settings

class SupabaseService:
    def __init__(self):
        if settings.SUPABASE_URL and settings.SUPABASE_KEY:
            self.client: Client = create_client(settings.SUPABASE_URL, settings.SUPABASE_KEY)
        else:
            self.client = None

    def get_member_session(self, member_id: str):
        if not self.client:
            return {"member_id": member_id, "state": {}}
        # Actual supabase fetch logic here
        return {}

supabase_service = SupabaseService()
