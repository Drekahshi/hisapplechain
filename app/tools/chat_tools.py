import hashlib
from typing import Dict, Any

def generate_heritage_cid(content: str, metadata: Dict[str, Any]) -> str:
    """
    [AGENT INSTRUCTION]: Deterministically generates a hash (CID-like) for cultural content.
    """
    combined = f"{content}_{str(metadata)}".encode()
    return hashlib.sha256(combined).hexdigest()

def list_cultural_asset(member_id: str, title: str, asset_type: str, content_hash: str) -> str:
    """
    [AGENT INSTRUCTION]: Registers a cultural asset on the CHAT ledger.
    """
    if not member_id.startswith("HPC-"):
        return "ERROR: Invalid member_id."

    # Mock registration
    asset_id = f"CHAT-ASSET-{content_hash[:8].upper()}"
    return (
        f"✅ ASSET_REGISTERED: {asset_id}\n"
        f"Title: {title}\n"
        f"Type: {asset_type}\n"
        f"Owner: {member_id}\n"
        f"Status: Pending validation by Cultural Council."
    )

def validate_authenticity_score(asset_id: str, validator_votes: list) -> Dict[str, Any]:
    """
    [AGENT INSTRUCTION]: Deterministically calculates authenticity score based on validator votes.
    """
    if not validator_votes:
        return {"score": 0, "status": "No votes"}

    score = sum(v.get("score", 0) for v in validator_votes) / len(validator_votes)
    return {
        "asset_id": asset_id,
        "score": score,
        "is_authenticated": score > 0.7,
        "message": "Authenticated" if score > 0.7 else "Needs more verification"
    }
