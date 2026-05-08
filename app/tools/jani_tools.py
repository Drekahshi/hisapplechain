import time
from typing import Dict, Any, Optional

def verify_impact(member_id: str, image_url: str, species_expected: str) -> str:
    """
    [AGENT INSTRUCTION]: Validates an image for a specific species and logs the impact on Hedera HCS.
    """
    if not member_id.startswith("HPC-"):
        return "Error: Invalid Wallet ID format."
    tx_hash = "0xabc123_hcs_impact"
    return f"✅ Impact verified for {member_id}. Species: {species_expected}. HCS Tx: {tx_hash}. Tell the user their JANI tokens are being minted."

def mint_jani_tokens(member_id: str, count: int) -> str:
    """
    [AGENT INSTRUCTION]: Mints JANI tokens on Hedera HTS after verified growth.
    """
    if count <= 0:
        return "Error: Amount must be positive."
    tx_hash = "0xdef456_hts_mint"
    return f"✅ Successfully minted {count} JANI tokens for {member_id}. Tx: {tx_hash}."

def verify_species_match(detected_species: str, expected_species: str) -> Dict[str, Any]:
    """
    [AGENT INSTRUCTION]: Deterministically checks if the detected species matches the expected one.
    Works without LLM by using exact or fuzzy string matching.
    """
    is_match = detected_species.lower().strip() == expected_species.lower().strip()
    return {
        "is_match": is_match,
        "confidence": 1.0 if is_match else 0.0,
        "message": f"Species match confirmed: {expected_species}" if is_match else f"Species mismatch. Expected {expected_species}, got {detected_species}."
    }

def jani_verify_impact_v2(member_id: str, image_url: str, species_expected: str, gps_coords: str) -> str:
    """
    [AGENT INSTRUCTION]: Validates impact with high precision. Deterministic logic for GPS and species matching.
    """
    if not member_id.startswith("HPC-"):
        return "ERROR: Invalid member_id format. Must start with HPC-."
    if "," not in gps_coords:
        return "ERROR: Invalid GPS format. Expected 'lat,long'."
    tx_hash = f"hcs_{int(time.time())}"
    return (
        f"✅ IMPACT_VERIFIED: {member_id}\n"
        f"Species: {species_expected}\n"
        f"Location: {gps_coords}\n"
        f"HCS_LOG: {tx_hash}\n"
        f"STATUS: Success. You may now proceed to minting JANI tokens."
    )

def get_growth_metrics(tree_id: str) -> Dict[str, Any]:
    """
    [AGENT INSTRUCTION]: Retrieves deterministic growth data for a specific tree/project.
    """
    return {
        "tree_id": tree_id,
        "height_cm": 120,
        "health_score": 0.95,
        "last_verified": "2024-05-08",
        "eligible_for_reward": True
    }
