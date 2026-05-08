from typing import Dict, Any, List

def calculate_wellness_reward(steps: int, sleep_hours: float, meditation_mins: int) -> Dict[str, Any]:
    """
    [AGENT INSTRUCTION]: Deterministically calculates HISA rewards based on daily biometrics.
    """
    step_reward = steps // 1000
    sleep_reward = 2 if sleep_hours >= 7 else 0
    meditation_reward = meditation_mins // 10

    total = step_reward + sleep_reward + meditation_reward

    return {
        "breakdown": {
            "steps": step_reward,
            "sleep": sleep_reward,
            "meditation": meditation_reward
        },
        "total_reward": total,
        "token": "HISA"
    }

def log_wellness_checkin(member_id: str, mood_score: int, biometrics: Dict[str, Any]) -> str:
    """
    [AGENT INSTRUCTION]: Logs a daily wellness check-in for a member.
    """
    if not (1 <= mood_score <= 10):
        return "ERROR: Mood score must be between 1 and 10."

    # Mock logging logic
    checkin_id = f"HISA-CK-{member_id[-4:]}"

    return (
        f"✅ WELLNESS_LOGGED: {checkin_id}\n"
        f"Member: {member_id}\n"
        f"Mood: {mood_score}/10\n"
        f"Status: Data synchronized with encrypted health vault."
    )

def analyze_wellness_trends(member_id: str, last_7_days: List[Dict[str, Any]]) -> str:
    """
    [AGENT INSTRUCTION]: Analyzes biometrics to provide deterministic health insights.
    """
    if not last_7_days:
        return "No data available for analysis."

    avg_steps = sum(d.get("steps", 0) for d in last_7_days) / len(last_7_days)

    trend = "improving" if avg_steps > 5000 else "sedentary"

    return (
        f"📈 WELLNESS_TREND: {trend.upper()}\n"
        f"Avg Steps: {int(avg_steps)}\n"
        f"Insight: Keep moving to maintain your HISA reward streaks!"
    )
