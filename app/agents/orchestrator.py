from typing import Dict, Any, List
from .specialized import ForesterAgent, BankerAgent, HistorianAgent, OracleAgent

class AgentOrchestrator:
    def __init__(self):
        self.agents = {
            "forester": ForesterAgent(),
            "banker": BankerAgent(),
            "historian": HistorianAgent(),
            "oracle": OracleAgent()
        }

    async def route_task(self, agent_key: str, task: str, context: Dict[str, Any]) -> Any:
        # Check for complex workflows first
        if agent_key == "workflow" and task == "impact_to_loan":
            # Import WorkflowManager here to avoid circular dependency
            from .workflows import workflow_manager
            return await workflow_manager.process_impact_to_loan(
                context.get("member_id"),
                context.get("image_url"),
                context.get("species")
            )

        agent = self.agents.get(agent_key)
        if not agent:
            return f"Agent {agent_key} not found."
        return await agent.execute_task(task, context)

orchestrator = AgentOrchestrator()
