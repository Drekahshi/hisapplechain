from typing import Dict, Any, List

def monitor_vault_apy(vault_id: str) -> str:
    """
    [AGENT INSTRUCTION]: Checks the current APY of a UMOJA liquidity vault.
    """
    apy = 12.5
    return f"The current APY for vault {vault_id} is {apy}%."

def execute_loan(member_id: str, collateral_amount_jani: float) -> str:
    """
    [AGENT INSTRUCTION]: Issues a loan in UMOS stablecoins based on JANI token collateral.
    """
    if collateral_amount_jani < 100:
        return "Error: Minimum collateral is 100 JANI."
    loan_amount = collateral_amount_jani * 0.5 # 50% LTV
    tx_hash = "0xloan789_umoja"
    return f"✅ Loan of {loan_amount} UMOS issued to {member_id}. Tx: {tx_hash}."

def calculate_yield_projection(amount: float, apy: float, duration_days: int) -> Dict[str, Any]:
    """
    [AGENT INSTRUCTION]: Deterministically calculates projected yield.
    """
    projected_interest = amount * (apy / 100) * (duration_days / 365)
    return {
        "principal": amount,
        "apy": apy,
        "duration_days": duration_days,
        "projected_yield": projected_interest,
        "total_at_maturity": amount + projected_interest
    }

def get_best_vault(member_id: str, amount_jani: float) -> str:
    """
    [AGENT INSTRUCTION]: Deterministically selects the highest-yielding vault for JANI staking.
    """
    vaults = [
        {"id": "V-LOW", "apy": 5.0, "risk": "low"},
        {"id": "V-MED", "apy": 12.0, "risk": "medium"},
        {"id": "V-HIGH", "apy": 25.0, "risk": "high"}
    ]
    best = max(vaults, key=lambda x: x["apy"])
    return (
        f"✅ VAULT_SELECTION: {best['id']}\n"
        f"APY: {best['apy']}%\n"
        f"Risk Level: {best['risk']}\n"
        f"Recommendation: Stake {amount_jani} JANI here for optimal growth."
    )

def execute_swap_to_umos(member_id: str, source_token: str, amount: float) -> str:
    """
    [AGENT INSTRUCTION]: Swaps any HPC token to UMOS stablecoin.
    """
    rates = {"JANI": 0.5, "HISA": 0.1, "CHAT": 0.3}
    rate = rates.get(source_token, 0.0)
    if rate == 0.0:
        return f"ERROR: Unrecognized source token {source_token}."
    dest_amount = amount * rate
    tx_hash = f"swap_{member_id}_{int(amount)}"
    return f"✅ SWAP_COMPLETE: {amount} {source_token} -> {dest_amount} UMOS. Tx: {tx_hash}."
