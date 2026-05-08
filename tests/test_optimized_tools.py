import pytest
from app.tools.jani_tools import jani_verify_impact_v2, verify_species_match
from app.tools.umoja_tools import calculate_yield_projection, get_best_vault
from app.tools.chat_tools import generate_heritage_cid, validate_authenticity_score
from app.tools.hisa_tools import calculate_wellness_reward

def test_jani_optimized():
    result = verify_species_match("Acacia", "acacia ")
    assert result["is_match"] is True

    impact = jani_verify_impact_v2("HPC-123", "url", "Acacia", "1.2,36.8")
    assert "✅ IMPACT_VERIFIED" in impact

def test_umoja_optimized():
    projection = calculate_yield_projection(1000, 10, 365)
    assert projection["projected_yield"] == 100

    vault = get_best_vault("HPC-123", 500)
    assert "V-HIGH" in vault

def test_chat_optimized():
    cid = generate_heritage_cid("story", {"author": "jules"})
    assert len(cid) == 64

    auth = validate_authenticity_score("asset-1", [{"score": 0.8}, {"score": 0.9}])
    assert auth["is_authenticated"] is True

def test_hisa_optimized():
    reward = calculate_wellness_reward(10000, 8, 20)
    assert reward["total_reward"] == 10 + 2 + 2 # 10 steps, 2 sleep, 2 meditation
