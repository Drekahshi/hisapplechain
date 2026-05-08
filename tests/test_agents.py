import pytest
from app.agents.orchestrator import orchestrator

@pytest.mark.asyncio
async def test_orchestrator_route_task():
    context = {"member_id": "HPC-1234"}
    result = await orchestrator.route_task("forester", "Verify a new tree", context)
    assert "The Forester" in result

@pytest.mark.asyncio
async def test_workflow_impact_to_loan():
    context = {
        "member_id": "HPC-1234",
        "image_url": "http://example.com/tree.jpg",
        "species": "Acacia"
    }
    result = await orchestrator.route_task("workflow", "impact_to_loan", context)
    assert "verification" in result
    assert "minting" in result
    assert "loan_offer" in result
    assert "✅ Impact verified" in result["verification"]
