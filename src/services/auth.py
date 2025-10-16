from supabase import create_client

from ..core.config import settings


def get_supabase_client():
    return create_client(settings.SUPABASE_URL, settings.SUPABASE_KEY)


def sign_up_user(email: str, password: str):
    client = get_supabase_client()
    response = client.auth.sign_up({"email": email, "password": password})
    return response


def sign_in_user(email: str, password: str):
    client = get_supabase_client()
    response = client.auth.sign_in_with_password({"email": email, "password": password})
    return response