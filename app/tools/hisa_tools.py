def map_biometrics_to_reward(member_id: str, heart_rate_avg: int, steps: int) -> str:
    """
    [AGENT INSTRUCTION]: Maps daily wellness biometrics to HISA token rewards.

    Args:
        member_id: Must be a valid HPC-XXXX ID.
        heart_rate_avg: Average heart rate.
        steps: Total steps for the day.
    """
    reward = steps // 1000 # 1 HISA per 1k steps
    # Mock token distribution
    return f"✅ Wellness reward for {member_id}: {reward} HISA tokens based on {steps} steps."

def provide_wellness_coaching(member_id: str, recent_scores: list) -> str:
    """
    [AGENT INSTRUCTION]: Generates wellness coaching advice based on recent health scores.
    """
    return f"Based on your recent scores {recent_scores}, we recommend focusing on hydration and 15 mins of meditation today."
