# Dummy service
class PolicySimulationService:
    def run_simulation(self, policy):
        return {"policy_id": policy.policy_id, "impact": 42}
