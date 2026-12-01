from typing import Dict, List
SessionStore = Dict[str, List[str]]
session_store: SessionStore = {}
def get_session_store() -> SessionStore:    return session_store
