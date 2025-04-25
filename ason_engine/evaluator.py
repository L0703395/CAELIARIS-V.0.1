class ASONEvaluator:
    def __init__(self, nodes):
        self.nodes = nodes

    def evaluate(self):
        results = []
        for node in self.nodes:
            result = self.evaluate_node(node)
            results.append({
                "refraction": node["refraction"],
                "evaluation": result
            })
        return results

    def evaluate_node(self, node):
        logic_type = node.get("logic", "unknown")
        question = node.get("question", "")
        intent = float(node.get("intent_score", 0))

        # Simplified logic response
        if logic_type == "pattern_alignment":
            output = f"Echo interprets: '{question}' as aligned pattern."
        elif logic_type == "contradiction_analysis":
            output = f"Axis disputes: '{question}' as unresolved contradiction."
        elif logic_type == "injustice_detection":
            output = f"Vox testifies: '{question}' may reflect latent injustice."
        else:
            output = "No defined logic for this type."

        return {
            "output": output,
            "intent_score": intent
        }